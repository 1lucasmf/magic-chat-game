#!/usr/bin/env python3
"""Initialize a reviewed, explicitly confirmed match. Private state never printed."""
import argparse, copy, json, os, secrets, uuid
from pathlib import Path
from prepare_lobby import digest,sha_bytes
from compare_decks import read_txt
from verify_cards import verify

ZONES=("library","hand","battlefield","graveyard","exile","command","outside","ceased")
MANA={s:0 for s in "WUBRGC"}
def checked_cards(meta):
    if isinstance(meta,dict) and "cards" in meta:meta=meta["cards"]
    if isinstance(meta,dict):return meta
    return {c["name"]:c for c in meta}
def verify_deck(raw,cmd,metadata):
    names=[n for n,q in read_txt(raw)]
    cards=[metadata[n] for n in set(names) if n in metadata]
    # Pairings must be independently approved during the explicit rules review.
    v=verify(raw,cmd,cards,commander_review=True)
    for n in cmd:
        c=metadata.get(n,{})
        if "can be your commander" in c.get("oracle_text",""):
            v["pending"]=[p for p in v["pending"] if p!=f"Commander eligibility review: {n}"]
    if v["errors"] or v["pending"]:raise ValueError("Lista não verificada: "+"; ".join(v["errors"]+v["pending"]))
def make_state(proposal,root,metadata,confirmation, *, rng=None):
    p=copy.deepcopy(proposal); ident=p.pop("proposal_id",None)
    if ident!=confirmation or digest(p)!=ident:raise ValueError("Confirmação não corresponde à proposta revisada.")
    config=p["config"]
    if config.get("confirmed") or config["rules"].get("confirmed"):raise ValueError("A proposta original deve estar não confirmada.")
    if len(p["decks"])!=(2 if config["format"]=="duel" else 4):raise ValueError("Quantidade incorreta de jogadores.")
    expected=[config["player_deck"]]+config["opponent_decks"]
    if any({"id":d["id"],"version":d["version"]}!=expected[i] for i,d in enumerate(p["decks"])):raise ValueError("Decks divergem da configuração.")
    rng=rng or secrets.SystemRandom();metadata=checked_cards(metadata)
    players=[];objects=[];turn_order=[];shuffles=[]
    # Validate every selected deck and hash before random operations.
    prepared=[]
    for d in p["decks"]:
        path=(root/d["deck_txt"]).resolve()
        if not path.is_relative_to(root.resolve()):raise ValueError("Caminho fora da biblioteca.")
        raw=path.read_bytes()
        if sha_bytes(raw)!=d["sha256"]:raise ValueError("Lista modificada desde a revisão; reabra o setup.")
        verify_deck(raw.decode(),d["commanders"],metadata)
        prepared.append(list(read_txt(raw.decode())))
    for i,(d,rows) in enumerate(zip(p["decks"],prepared),1):
        pid=f"P{i}";turn_order.append(pid)
        zones={k:[] for k in ZONES};cmds=[];j=0
        for name,qty in rows:
            for _ in range(qty):
                j+=1;oid=f"{pid}-C{j:03d}";c=metadata[name]
                is_cmd=name in d["commanders"];zone="command" if is_cmd else "library";zones[zone].append(oid)
                if is_cmd:cmds.append(oid)
                pt=None
                try:pt={"power":int(c["power"]),"toughness":int(c["toughness"])}
                except (KeyError,ValueError,TypeError):pass
                objects.append({"id":oid,"card_id":c["oracle_id"],"name":name,"owner":pid,"controller":pid,"zone":zone,"object_revision":0,"token":False,"copy":False,"tapped":False,"face_down":False,"summoning_sick":False,"damage":0,"counters":{},"base_pt":pt,"effective_pt":pt,"attachments":[],"keywords":c.get("keywords",[]),"oracle_ref":c.get("scryfall_uri"),"mana_cost":c.get("mana_cost") or None,"abilities":[],"mana_options":[]})
        if j!=100 or len(cmds)!=len(d["commanders"]):raise ValueError("Contagem/comandantes incorretos.")
        rng.shuffle(zones["library"]);shuffles.append(f"initial-shuffle-{pid}")
        zones["hand"]=zones["library"][:7];zones["library"]=zones["library"][7:]
        hand=set(zones["hand"])
        for o in objects:
            if o["id"] in hand:o["zone"]="hand"
        players.append({"id":pid,"name":"Você" if i==1 else f"Adversário {i-1} — {d['name']}","life":config["rules"]["starting_life"],"deck":{"id":d["id"],"version":d["version"]},"zones":zones,"commander_ids":cmds,"commander_casts":{x:0 for x in cmds},"commander_damage_received":{},"land_plays_used":0,"land_plays_allowed":1,"draw_step_completed":False,"mana_pool":dict(MANA),"poison":0,"max_hand_size":7,"mulligans":0,"eliminated":False})
    rng.shuffle(turn_order);config["confirmed"]=True;config["rules"]["confirmed"]=True
    match_id=uuid.uuid4().hex[:12]
    state={"schema_version":"0.3.0","match_id":match_id,"revision":0,"status":"mulligan","config":config,"turn":0,"step":"pregame","active_player":None,"priority":None,"turn_order":turn_order,"consecutive_passes":0,"players":players,"objects":objects,"stack":[],"triggers":[],"effects":[],"combat":{"attackers":[],"blocks":[],"damage_step":None},"pending_decision":{"id":"initial-mulligan","actor":"P1","kind":"mulligan","legal_options":["keep","mulligan"],"source_id":None},"rng":{"method":"SystemRandom shuffle; stored order is authoritative","private_state":None,"shuffle_event_ids":shuffles},"last_event_id":None,"winner_ids":[],"notes":[f"Lobby {ident}; modo {p['mode']}; perfis adversários "+", ".join(p["opponent_pilots"]),"Avaliar London mulligan separadamente; nenhum turno iniciado.", "Contexto de Bracket: "+json.dumps(p.get("bracket_context",[]),ensure_ascii=False)]}
    assert_integrity(state);return state
def assert_integrity(state):
    objects={o["id"]:o for o in state["objects"]}
    if len(objects)!=len(state["objects"]):raise ValueError("IDs duplicados.")
    seen=set()
    for p in state["players"]:
        if any(v<0 for v in p["mana_pool"].values()):raise ValueError("Mana negativa.")
        for zone,ids in p["zones"].items():
            for oid in ids:
                if oid in seen or oid not in objects or objects[oid]["zone"]!=zone:raise ValueError("Objeto duplicado ou zona divergente.")
                seen.add(oid)
    if any(o["id"] not in seen and o["zone"]!="stack" for o in objects.values()):raise ValueError("Objeto sem zona.")
    for p in state["players"]:
        if sum(1 for o in objects.values() if o["owner"]==p["id"] and not o["token"] and not o["copy"])!=100:raise ValueError("Conservação de 100 cartas falhou.")
    return True
def initial_public(state,metadata):
    """Only pregame projection: own hand, public commands, counts. No library order or other hands."""
    if state["status"]!="mulligan" or state["step"]!="pregame":raise ValueError("Projeção inicial somente antes do jogo.")
    metadata=checked_cards(metadata);objects={o["id"]:o for o in state["objects"]}
    def card(oid):
        o=objects[oid];c=metadata[o["name"]];pt=o["effective_pt"]
        return {"id":oid,"name":o["name"],"cost":o["mana_cost"],"type":c["type_line"],"pt":f"{pt['power']}/{pt['toughness']}" if pt else None,"tapped":None,"status":o["zone"],"counters":{},"abilities":[],"image_reference":c.get("scryfall_uri")}
    players=[]
    for p in state["players"]:
        z=p["zones"]
        players.append({"id":p["id"],"name":p["name"],"life":p["life"],"hand_count":len(z["hand"]),"library_count":len(z["library"]),"graveyard_count":0,"exile_count":0,"commander_damage_received":{},"battlefield":[],"command":[card(x) for x in z["command"]],"graveyard_visible":[],"exile_visible":[],"treasures":0,"mana_pool":dict(MANA),"available_sources":[]})
    mid=state["match_id"];rev=state["revision"]
    return {"schema_version":"0.3.0","match_id":mid,"revision":rev,"viewer_id":"P1","turn":0,"step":"pregame","active_player":None,"priority":None,"players":players,"viewer_hand":[card(x) for x in state["players"][0]["zones"]["hand"]],"stack":[],"public_triggers":[],"public_effects":[],"combat":state["combat"],"land_plays_remaining":0,"recent_events":["Grimórios embaralhados; mãos iniciais compradas. Primeiro jogador: "+state["turn_order"][0]+".","Aguardando mulligan."],"next_actions":[{"label":"Manter mão","command":f"Partida {mid} rev {rev}: manter mão","match_id":mid,"revision":rev},{"label":"Mulligan","command":f"Partida {mid} rev {rev}: mulligan","match_id":mid,"revision":rev}],"coach_note":None}
def save_private(path,state):
    path.parent.mkdir(parents=True,exist_ok=True,mode=0o700)
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,"w") as f:json.dump(state,f,ensure_ascii=False)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("proposal",type=Path);p.add_argument("--root",required=True,type=Path);p.add_argument("--metadata",required=True,type=Path);p.add_argument("--confirm",required=True);p.add_argument("--private-state",required=True,type=Path);p.add_argument("--rules-reviewed",action="store_true");a=p.parse_args()
    if not a.rules_reviewed:p.error("A arbitragem deve confirmar regras atuais, pareamento de comandantes, Bracket e acordo antes de iniciar.")
    meta=json.loads(a.metadata.read_text());proposal=json.loads(a.proposal.read_text());state=make_state(proposal,a.root,meta,a.confirm);save_private(a.private_state,state);print(json.dumps(initial_public(state,meta),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
