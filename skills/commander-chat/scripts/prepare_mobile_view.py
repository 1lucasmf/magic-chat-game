#!/usr/bin/env python3
"""Build a neutral mobile view from an authorised public projection, never a private state."""
import argparse, json
from pathlib import Path
from urllib.parse import urlparse

def https_url(value):
    return isinstance(value,str) and urlparse(value).scheme=="https" and bool(urlparse(value).hostname)

def build(public, details):
    if public.get("schema_version")!="0.3.0" or any(k in public for k in ("objects","rng","config","zones")):
        raise ValueError("Apenas projeção pública 0.3.0 é permitida.")
    mid=public["match_id"];rev=public["revision"];viewer=public["viewer_id"]
    if type(rev)!=int or rev<0:raise ValueError("Revisão inválida.")
    players=public["players"]
    own=next((p for p in players if p["id"]==viewer),None)
    if own is None or len(public["viewer_hand"])!=own["hand_count"]:
        raise ValueError("Mão incompleta ou jogador não encontrado; reconstruir visão pública.")
    if any("zones" in p or "hand" in p or "library" in p for p in players):
        raise ValueError("Dados ocultos na entrada.")
    gaps=[];seen=set()
    def card(c, zone, owner):
        cid=c["id"]
        if cid in seen:raise ValueError("Instância pública duplicada.")
        seen.add(cid)
        status=c.get("status","")
        normalized=status.casefold().replace("-","_").replace(" ","_")
        masked=any(x in normalized for x in ("face_down","face_para_baixo","virada_para_baixo")) or normalized in ("morph","megamorph","disguise","manifest","cloak","oculta")
        if masked:
            return {"id":cid,"name":"Carta com face para baixo","zone":zone,"owner_id":owner,"status":status,
                    "cost":None,"type":"Oculta","pt":c.get("pt") if zone=="battlefield" else None,
                    "tapped":c.get("tapped"),"counters":c.get("counters",{}),"description_pt":"Identidade oculta.",
                    "source_url":None,"image_url":None,"abilities":[],"inspect_command":f"Partida {mid} rev {rev}: consultar {cid}"}
        name=c["name"];d=details.get(name,{})
        exact=d.get("name")==name and https_url(d.get("source_url"))
        text=d.get("description_pt") if exact else None
        img=d.get("image_url") if exact and https_url(d.get("image_url")) else None
        src=d.get("source_url") if exact else c.get("image_reference")
        src=src if https_url(src) else None
        if not isinstance(text,str) or not text.strip():
            text=None
            gaps.append({"id":cid,"name":name,"issue":"description_missing"})
        if not img:gaps.append({"id":cid,"name":name,"issue":"image_unavailable"})
        return {"id":cid,"name":name,"zone":zone,"owner_id":owner,"status":status,
                "cost":c.get("cost"),"type":c["type"],"pt":c.get("pt"),"tapped":c.get("tapped"),
                "counters":c.get("counters",{}),"description_pt":text,"source_url":src,"abilities":c.get("abilities",[]),
                "image_url":img,"inspect_command":f"Partida {mid} rev {rev}: consultar {cid}"}
    hand=[card(c,"hand",viewer) for c in public["viewer_hand"]]
    board=[]
    for p in players:
        row={k:p[k] for k in ("id","name","life","hand_count","library_count","graveyard_count","exile_count","commander_damage_received","treasures","mana_pool","available_sources")}
        for zone in ("battlefield","command","graveyard_visible","exile_visible"):
            row[zone]=[card(c,zone,p["id"]) for c in p[zone]]
        board.append(row)
    valid_actions=[]
    for a in public["next_actions"]:
        if a["match_id"]!=mid or a["revision"]!=rev:
            raise ValueError("Controle desatualizado; refazer visão.")
        # Reject explicit recommendation labels; the upstream referee must
        # still supply neutral actions and not curate a strategic subset.
        if any(x in a["label"].casefold() for x in ("recomendad","melhor jogada","sugestão","sugestao")):
            raise ValueError("Controle não neutro; refazer opções sem recomendação.")
        valid_actions.append({k:a[k] for k in ("label","command","match_id","revision")})
    return {"view":"mobile","match_id":mid,"revision":rev,"viewer_id":viewer,
            "turn":public["turn"],"step":public["step"],"active_player":public["active_player"],
            "priority":public["priority"],"players":board,"hand":hand,
            "stack":public["stack"],"triggers":public["public_triggers"],
            "effects":public["public_effects"],"combat":public["combat"],
            "land_plays_remaining":public["land_plays_remaining"],
            "recent_events":public["recent_events"][-3:],"actions":valid_actions,
            "selected_card":None,"coach":"on_request_or_neutral_alert",
            "coverage":{"hand_count":len(hand),"missing":gaps,
                        "all_descriptions_ready":not any(g["issue"]=="description_missing" for g in gaps)}}

def economical(public, details, previous=None, focus_ids=()):
    """Compact public-only projection; inspection and selection remain available."""
    view=build(public,details)
    prior=None
    if previous is not None:
        prior=build(previous,{})
        if (prior["match_id"],prior["viewer_id"])!=(view["match_id"],view["viewer_id"]) or prior["revision"]>view["revision"]:
            raise ValueError("Projeção anterior incompatível.")
    fields=("id","name","zone","owner_id","status","cost","type","pt","tapped","counters")
    def short(c):
        return {k:c[k] for k in fields}
    def board(v):
        return {c["id"]:short(c) for p in v["players"] for z in ("battlefield","command","graveyard_visible","exile_visible") for c in p[z]}
    before=board(prior) if prior is not None else {}
    after=board(view)
    changed=[c for cid,c in after.items() if before.get(cid)!=c] if prior is not None else []
    removed=[c for cid,c in before.items() if cid not in after]
    old_hand={c["id"] for c in prior["hand"]} if prior is not None else set()
    # With no trusted predecessor, do not assert any card was newly drawn.
    focus=set(focus_ids)
    if public["step"]=="pregame":
        focus.update(c["id"] for c in view["hand"])
    elif prior is not None:
        focus.update(c["id"] for c in view["hand"] if c["id"] not in old_hand)
    for a in view["combat"].get("attackers",[]):
        focus.add(a.get("attacker") or a.get("attacker_id"))
    for b in view["combat"].get("blocks",[]):
        focus.update((b.get("attacker") or b.get("attacker_id"),b.get("blocker") or b.get("blocker_id")))
    cards={c["id"]:c for c in view["hand"]}
    cards.update({c["id"]:c for p in view["players"] for z in ("battlefield","command","graveyard_visible","exile_visible") for c in p[z]})
    if any(cid not in cards for cid in focus_ids):
        raise ValueError("Consulta fora da visão pública.")
    view["focus_cards"]=[c for cid,c in cards.items() if cid in focus]
    view["hand"]=[{**short(c),"inspect_command":c["inspect_command"]} for c in view["hand"]]
    for p in view["players"]:
        for z in ("battlefield","command"):
            p[z]=[{**short(c),"inspect_command":c["inspect_command"]} for c in p[z]]
        # Public grave/exile accessible on request; counts remain in the scoreboard.
        for z in ("graveyard_visible","exile_visible"):
            del p[z]
    view["changes"]={"baseline_revision":prior["revision"] if prior is not None else None,
                     "updated":changed,"removed":removed}
    gaps=[g for g in view["coverage"]["missing"] if g["id"] in focus]
    view["coverage"].update(missing=gaps,all_descriptions_ready=not any(g["issue"]=="description_missing" for g in gaps))
    view["view"]="economical"
    return view

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("public",type=Path);parser.add_argument("--cards",type=Path,required=True)
    parser.add_argument("--mode",choices=("immersive","economical"),default="immersive")
    parser.add_argument("--previous",type=Path)
    parser.add_argument("--focus",action="append",default=[])
    args=parser.parse_args()
    public=json.loads(args.public.read_text());details=json.loads(args.cards.read_text())
    result=(economical(public,details,json.loads(args.previous.read_text()) if args.previous else None,args.focus)
            if args.mode=="economical" else build(public,details))
    print(json.dumps(result,ensure_ascii=False,separators=(",",":")) if args.mode=="economical" else json.dumps(result,ensure_ascii=False,indent=2))
