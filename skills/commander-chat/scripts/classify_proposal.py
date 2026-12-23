#!/usr/bin/env python3
"""Annotate a reviewed lobby with evidence from its exact deck lists, without rerolling."""
import argparse,copy,json
from pathlib import Path
from prepare_lobby import digest,sha_bytes,suggested
from assess_bracket import assess,RULES
from compare_decks import read_txt

def classify(proposal,root,intents,rules):
    p=copy.deepcopy(proposal)
    old=p.pop("proposal_id",None)
    if old!=digest(p):raise ValueError("Proposta inválida ou alterada.")
    if p["config"]["confirmed"]:raise ValueError("Classificar antes de confirmar.")
    applied={}
    for d in p["decks"]:
        key=d["id"]+"/"+d["version"]
        if key not in intents:continue
        path=(root/d["deck_txt"]).resolve()
        if not path.is_relative_to(root.resolve()):raise ValueError("Caminho inválido.")
        raw=path.read_bytes()
        if sha_bytes(raw)!=d["sha256"]:raise ValueError("Lista mudou; reabra o lobby.")
        intent=intents[key]
        if intent.get("current_rules_verified") is not True or intent.get("complete_list_verified") is not True:
            raise ValueError("Conferir fonte vigente e lista integral antes de classificar.")
        a=assess([n for n,q in read_txt(raw.decode())],intent,rules)
        b=suggested({"bracket_assessment":a})
        applied[key]={"id":d["id"],"version":d["version"],"estimate":b,
            "minimum":a["minimum_by_known_constraints"],"assessment_status":a["status"],
            "needs_classification":a["status"]!="confirmed" or b is None,
            "game_changer_count":a["game_changer_count"],"fast_mana_count":a["fast_mana_count"],
            "rule_snapshot":a["rule_snapshot"],"unknown_traits":a["unknown_traits"],
            "causes":a["causes"],"rationale":a["rationale"]}
    if set(intents)-set(applied):raise ValueError("Intent para deck que não pertence à proposta.")
    p["bracket_context"]=[applied.get(c["id"]+"/"+c["version"],c) for c in p["bracket_context"]]
    # Original proposal warnings describe first review; replace bracket messages
    # for newly reviewed decks and regenerate the table comparison.
    p["warnings"]=[w for w in p["warnings"] if not w.startswith("Mesa mista") and not any(
        w.startswith(f"{d['name']} / {d['version']}:") and (": avaliar Bracket" in w or "estimado, revisar estratégia" in w)
        for d in p["decks"] if d["id"]+"/"+d["version"] in applied)]
    for c in applied.values():
        b=c["estimate"]
        p["warnings"].append(f"{c['id']}/{c['version']}: "+(f"B{b} ({c['assessment_status']})" if b is not None else f"nível indeterminado; piso conhecido B{c['minimum']}")+". "+c["rationale"])
    filter_level=p["config"].get("bracket")
    for i,c in enumerate(p["bracket_context"]):
        if filter_level is not None and p.get("selection_modes",["specific"]*len(p["decks"]))[i]=="random" and c["estimate"]!=filter_level:
            p["warnings"].append(f"Reclassificação de sorteado {c['id']} diverge do filtro B{filter_level}. Oferecer manter explicitamente como escolha livre ou sortear de novo; não relaxar silenciosamente.")
    levels=[c["estimate"] for c in p["bracket_context"] if c["estimate"] is not None]
    if levels and max(levels)>min(levels):p["warnings"].append(f"Mesa mista B{min(levels)}–B{max(levels)}; diferença de nível pode influenciar o confronto.")
    p["rules_snapshot"]=rules["effective_date"];p["proposal_id"]=digest(p)
    return p
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("proposal",type=Path);parser.add_argument("--root",type=Path,required=True)
    parser.add_argument("--intents",type=Path,required=True,help="JSON id/version -> strategic intent assessed from complete list")
    parser.add_argument("--rules",type=Path,default=RULES)
    args=parser.parse_args()
    print(json.dumps(classify(json.loads(args.proposal.read_text()),args.root,json.loads(args.intents.read_text()),json.loads(args.rules.read_text())),ensure_ascii=False,indent=2))
