#!/usr/bin/env python3
"""Calculate the bracket floor from the dated WotC snapshot; expert review determines final bracket."""
import argparse, json, re
from pathlib import Path
from datetime import date

RULES=Path(__file__).resolve().parents[1]/"references/catalog/bracket-rules.json"

def assess(names, intent, rules):
    found={}
    keys={n.casefold() for n in names}
    for group, cards in rules["game_changers"].items():
        for name in cards:
            if name.casefold() in keys or any(k.startswith(name.casefold()+" // ") for k in keys):
                found.setdefault(name,[]).append(group)
    gc=len(found); fast=sum("permanent_fast_mana" in g for g in found.values())
    floor=1
    causes=[]
    if gc: floor=max(floor,3); causes.append(f"{gc} Game Changer(s)")
    if fast or gc>3: floor=max(floor,4); causes.append("Fast mana ou mais de 3 Game Changers")
    if fast>3 or gc>6: floor=5; causes.append("Mais de 3 fast-mana ou 6 Game Changers")
    traits={"two_card_combo":4,"multiple_extra_turns":4,"mass_land_denial":5}
    unknown=[k for k in traits if intent.get(k) is None]
    for k,minimum in traits.items():
        if intent.get(k) is True: floor=max(floor,minimum); causes.append(k)
    desired=intent.get("strategic_bracket")
    rationale=intent.get("rationale","")
    reviewed=intent.get("current_rules_verified") is True and intent.get("complete_list_verified") is True
    final=max(floor,desired) if type(desired) is int and 1<=desired<=5 and rationale.strip() and reviewed and not unknown else None
    return {"rule_snapshot":rules["effective_date"],"source":rules["source"],"evaluated_at":date.today().isoformat(),"game_changers":found,"game_changer_count":gc,"fast_mana_count":fast,"minimum_by_known_constraints":floor,"strategic_bracket":desired,"estimated_bracket":final,"status":"confirmed" if final is not None else "provisional","causes":causes,"unknown_traits":unknown,"rationale":rationale,"note":"O mínimo não é o Bracket final. Revisão estratégica e regras oficiais atuais são indispensáveis."}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("deck",type=Path);p.add_argument("--intent",type=Path,required=True);a=p.parse_args()
    names=[]
    for line in a.deck.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():continue
        m=re.fullmatch(r"[1-9]\d*\s+(\S.*)",line.strip())
        if not m:p.error("Lista TXT não normalizada")
        names.append(m[1].strip())
    print(json.dumps(assess(names,json.loads(a.intent.read_text()),json.loads(RULES.read_text())),ensure_ascii=False,indent=2))
if __name__=="__main__": main()
