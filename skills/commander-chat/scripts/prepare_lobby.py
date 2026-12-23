#!/usr/bin/env python3
"""Resolve a public lobby proposal; never shuffle, reveal hidden data, or start play."""
import argparse, hashlib, json, secrets, re
from pathlib import Path
from collections import Counter

STYLES=("auto","aggro","midrange","control","combo","tempo","ramp","political")
ORIGINS=("precon","precon_upgraded","custom","edhrec_average")
EXPERIENCE={"difficulty":("casual","advanced","expert"),"coach":("instructive","guided","review","on_demand"),"triggers":("explicit","hint","manual"),"corrections":("learning","strict"),"view":("adaptive","full","compact")}
PROTOCOL="0.5.1"
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def digest(data):return sha_bytes(json.dumps(data,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode())
def ref(e):return {"id":e["id"],"version":e["version"]}
def ready(e):
    v=e.get("validation",{})
    return e.get("status") in ("verified","pending") and all(v.get(k) is True for k in ("structural","metadata","commander","legality"))
def suggested(e):
    b=e.get("bracket_assessment",{})
    if b.get("status")=="confirmed":return b.get("estimated_bracket")
    floor=b.get("minimum_by_known_constraints")
    goal=b.get("strategic_bracket")
    return max(floor,goal) if isinstance(floor,int) and isinstance(goal,int) else None
def build_index(catalog, revision):
    entries=[]
    for e in catalog["entries"]:
        item={k:e[k] for k in ("id","version","name","status","active","commanders","origin_type","colors","themes","primary_style","secondary_styles","tags","sha256","deck_txt","manifest_json","bracket_assessment","validation")}
        item["source_filters"]={k:e.get("source_filters",{}).get(k) for k in ("matchmaking_preferred","precon_comparison")}
        item["training_ready"]=ready(e)
        item["suggested_bracket"]=suggested(e)
        # Omit verbose validation text; keep evidence flags and complete compact bracket assessment.
        item["validation"]={k:v for k,v in item["validation"].items() if k!="notes"}
        item["bracket_assessment"]={k:v for k,v in item["bracket_assessment"].items() if k not in ("rationale","note","source")}
        entries.append(item)
    return {"protocol_version":PROTOCOL,"catalog_revision":revision,"entries":entries}
def load_catalog(path):
    b=path.read_bytes();c=json.loads(b)
    return c,c.get("catalog_revision") or sha_bytes(b)
def review(catalog,revision,request, *, rng=None, current_snapshot=None):
    rng=rng or secrets.SystemRandom()
    def fail(*errors, status="invalid"):
        return {"status":status,"errors":list(errors),"proposal":None}
    if request.get("protocol_version") not in (PROTOCOL,"0.5.0"):return fail("Versão de lobby não suportada.")
    if request.get("catalog_revision")!=revision:return fail("Catálogo mudou. Reabra o setup.",status="stale_catalog")
    fmt=request.get("format");slots=request.get("opponents");mode=request.get("mode","auto");bracket=request.get("bracket")
    if fmt not in ("duel","multiplayer") or not isinstance(slots,list) or len(slots)!=(1 if fmt=="duel" else 3):return fail("Duelo exige 1 oponente; mesão exige 3.")
    if mode not in ("auto","training","verified") or (bracket is not None and (type(bracket)!=int or not 1<=bracket<=5)):return fail("Modo ou Bracket inválido.")
    exp=request.get("experience",{})
    if any(exp.get(k) not in v for k,v in EXPERIENCE.items()) or exp.get("referee") is not True:return fail("Configuração de experiência inválida; árbitro obrigatório.")
    if request.get("preset") not in ("mesa_do_flavio","aprendizado","competitivo","personalizado"):return fail("Perfil inválido.")
    if type(request.get("starting_life"))!=int or not 1<=request["starting_life"]<=100:return fail("Vida inicial inválida.")
    allow_mirrors=request.get("allow_mirrors",False)
    if type(allow_mirrors)!=bool:return fail("Configuração de espelhos inválida.")
    entries=catalog["entries"]; by_key={(e["id"],e["version"]):e for e in entries}
    if len(by_key)!=len(entries):return fail("Catálogo contém versões duplicadas.")
    def exact(r):
        if not isinstance(r,dict):return None
        return by_key.get((r.get("id"),r.get("version")))
    def reason(e,exact_choice):
        if e is None:return "Versão não encontrada."
        if e.get("status") not in ("verified","pending") or e.get("validation",{}).get("structural") is not True:
            return "Lista incompleta ou inválida; conferir antes de jogar."
        # A complete selected list may need fresh Oracle review; never let a cache
        # or incomplete Portuguese guide prevent selecting it. Initializer validates.
        if exact_choice:return None
        if not ready(e):return "Lista ainda exige validação de Oracle ou legalidade."
        if bracket is not None:
            a=e.get("bracket_assessment",{})
            if not current_snapshot or a.get("rule_snapshot")!=current_snapshot:
                return "Reclassificar com regras atuais antes do sorteio filtrado."
            if suggested(e)!=bracket:return "Estimativa diferente do filtro de sorteio."
        return None
    selected=[exact(request.get("player_deck"))]; why=reason(selected[0],True)
    if why:return fail("Meu deck: "+why,status="needs_validation" if selected[0] else "invalid")
    # Reserve all specific choices before drawing random slots, including those appearing later.
    exact_slots={}
    used={selected[0]["id"]}
    for i,slot in enumerate(slots):
        if not isinstance(slot,dict) or slot.get("pilot") not in STYLES:return fail(f"Perfil inválido no adversário {i+1}.")
        if slot.get("mode")=="specific":
            e=exact(slot.get("deck"));why=reason(e,True)
            if why:return fail(f"Adversário {i+1}: {why}",status="needs_validation" if e else "invalid")
            if not allow_mirrors and e["id"] in used:return fail(f"Adversário {i+1}: família repetida; escolha outro deck.")
            exact_slots[i]=e;used.add(e["id"])
        elif slot.get("mode")!="random":return fail(f"Seleção inválida no adversário {i+1}.")
    output=[]
    # Uniform family selection with backtracking feasibility across filters. No silent relaxation.
    random_ids=[i for i,s in enumerate(slots) if s["mode"]=="random"]
    pools={}
    for i in random_ids:
        filters=slots[i].get("filters",{})
        if not isinstance(filters,dict) or set(filters)-{"origin","style","theme","tags","colors"}:return fail(f"Filtros inválidos no adversário {i+1}.")
        if filters.get("origin") not in (None,"",*ORIGINS) or filters.get("style") not in (None,"",*STYLES):return fail(f"Filtro desconhecido no adversário {i+1}.")
        group={}
        for e in entries:
            if not (e.get("active") or e.get("source_filters",{}).get("matchmaking_preferred")) or (not allow_mirrors and e["id"] in used) or reason(e,False):continue
            if filters.get("origin") and e["origin_type"]!=filters["origin"]:continue
            if filters.get("style") not in (None,"","auto") and filters["style"] not in [e["primary_style"]]+e.get("secondary_styles",[]):continue
            if filters.get("theme") and filters["theme"].casefold() not in [x.casefold() for x in e.get("themes",[])]:continue
            if not set(filters.get("tags",[]))<=set(e.get("tags",[])):continue
            if filters.get("colors") and set(filters["colors"])!=set(e.get("colors",[])):continue
            group.setdefault(e["id"],[]).append(e)
        pools[i]=group
    def compatible(order, occupied):
        if not order:return True
        i=order[0]
        return any(compatible(order[1:],occupied|{f}) for f in pools[i] if allow_mirrors or f not in occupied)
    occupied=set(used)
    for pos,i in enumerate(random_ids):
        viable=[f for f in sorted(pools[i]) if (allow_mirrors or f not in occupied) and compatible(random_ids[pos+1:],occupied|{f})]
        if not viable:return fail(f"Sem combinação suficiente para o adversário {i+1}; reveja os filtros ou escolha especificamente.",status="insufficient_pool")
        family=rng.choice(viable);variants=pools[i][family];active=[v for v in variants if v.get("active")]
        exact_slots[i]=active[0] if len(active)==1 else rng.choice(sorted(variants,key=lambda e:e["version"]));occupied.add(family)
    selected.extend(exact_slots[i] for i in range(len(slots)))
    warnings=[]
    context=[]
    for e in selected:
        a=e.get("bracket_assessment",{})
        current=bool(current_snapshot and a.get("rule_snapshot")==current_snapshot)
        b=suggested(e) if current else None
        floor=a.get("minimum_by_known_constraints") if current else None
        context.append(dict(ref(e),estimate=b,minimum=floor,
            assessment_status=a.get("status") if current else "stale",
            needs_classification=not current or a.get("status")!="confirmed" or b is None,
            game_changer_count=a.get("game_changer_count") if current else None,
            fast_mana_count=a.get("fast_mana_count") if current else None,
            rule_snapshot=a.get("rule_snapshot"),
            unknown_traits=a.get("unknown_traits",[]) if current else [],
            causes=a.get("causes",[]) if current else []))
        if not current or b is None:
            warnings.append(f"{e['name']} / {e['version']}: avaliar Bracket pela lista e regras atuais; falta de rótulo não impede seleção.")
        elif a.get("status")!="confirmed":
            warnings.append(f"{e['name']} / {e['version']}: B{b} estimado, revisar estratégia; não é garantia de poder.")
        if not ready(e):warnings.append(f"{e['name']}: verificar Oracle, comandantes e legalidade antes de abrir; não alterar a lista.")
        if bracket is not None and b is not None and b!=bracket:warnings.append(f"{e['name']}: estimativa B{b}; filtro de sorteio B{bracket}. Escolha explícita preservada.")
        if e.get("origin_type")=="precon" and e.get("source_filters",{}).get("precon_comparison")!="official_match":warnings.append(f"{e['name']}: precon do EDHREC; conferência oficial independente pendente. Jogar com a lista original registrada, sem ajustes.")
    levels=[c["estimate"] for c in context if c["estimate"] is not None]
    if levels and max(levels)-min(levels)>=1:
        warnings.append(f"Mesa mista B{min(levels)}–B{max(levels)} (estimativas onde disponíveis); diferença de nível pode influenciar o confronto.")
    config={"version":"0.3.0","format":fmt,"bracket":bracket,"preset":request["preset"],"experience":exp,"rules":{"variant":"commander_adapted_1v1" if fmt=="duel" else "commander_multiplayer","starting_life":request["starting_life"],"commander_damage":21,"free_mulligans":0 if fmt=="duel" else 1,"first_player_draw":fmt=="multiplayer","house_rules":[],"confirmed":False},"player_deck":ref(selected[0]),"opponent_decks":[ref(x) for x in selected[1:]],"confirmed":False}
    if request["starting_life"]!=40:config["rules"]["house_rules"].append("Vida inicial alterada por acordo.")
    proposal={"protocol_version":PROTOCOL,"catalog_revision":revision,"mode":"auto","bracket_context":context,"rules_snapshot":current_snapshot,"config":config,"selection_modes":["specific"]+[slot["mode"] for slot in slots],"opponent_pilots":[slot["pilot"] for slot in slots],"decks":[dict(ref(e),sha256=e["sha256"],deck_txt=e["deck_txt"],commanders=e["commanders"],name=e["name"]) for e in selected],"warnings":warnings}
    proposal["proposal_id"]=digest(proposal)
    return {"status":"review_required","errors":[],"proposal":proposal}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("catalog",type=Path);p.add_argument("--request",type=Path);p.add_argument("--index",type=Path);p.add_argument("--rules-snapshot");a=p.parse_args()
    catalog,revision=load_catalog(a.catalog)
    if a.index:
        a.index.write_text(json.dumps(build_index(catalog,revision),ensure_ascii=False,separators=(",",":"))+"\n");return
    if not a.request:p.error("request obrigatório; usar rules-snapshot verificado para filtrar Bracket")
    print(json.dumps(review(catalog,revision,json.loads(a.request.read_text()),current_snapshot=a.rules_snapshot),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
