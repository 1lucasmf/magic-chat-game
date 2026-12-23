#!/usr/bin/env python3
"""Check normalized list against supplied current Oracle/Scryfall metadata. No network requests."""
import argparse,json,re
from pathlib import Path
def verify(deck, commanders, cards, *, allowed_repeats=(), commander_review=False):
    errors=[]; pending=[]; found={}
    names={}; metadata={}
    for c in cards:
        if c.get("name"):metadata[c["name"].casefold()]=c
    for line in deck.splitlines():
        if not line.strip():continue
        m=re.fullmatch(r"([1-9]\d*)\s+(\S.*)",line.strip())
        if not m:errors.append(f"Malformed: {line}");continue
        k=m[2].strip().casefold()
        if k in names:errors.append(f"Duplicate line: {m[2]}")
        names[k]=names.get(k,0)+int(m[1])
    if sum(names.values())!=100:errors.append("Deck must contain exactly 100 cards.")
    if not commanders or len(commanders)!=len(set(x.casefold() for x in commanders)):errors.append("Commanders missing or duplicated.")
    if len(commanders)>2:pending.append("Especial combinação de comandantes: confirmar regras.")
    ci=set()
    for cmd in commanders:
        k=cmd.casefold(); c=metadata.get(k)
        if names.get(k)!=1:errors.append(f"Commander must occur once: {cmd}")
        if not c:pending.append(f"Missing commander metadata: {cmd}");continue
        if c.get("color_identity") is None:pending.append(f"Missing commander color identity: {cmd}")
        ci.update(c.get("color_identity") or [])
        t=c.get("type_line","")
        if not ("Legendary" in t and "Creature" in t):pending.append(f"Commander eligibility review: {cmd}")
    if len(commanders)>1 and not commander_review:pending.append("Confirm compatibility of multiple commanders.")
    for k,q in names.items():
        c=metadata.get(k)
        if not c:pending.append(f"Missing exact Oracle metadata: {k}");continue
        found[k]={"name":c["name"],"oracle_id":c.get("oracle_id"),"scryfall_uri":c.get("scryfall_uri")}
        if c.get("legalities",{}).get("commander") not in ("legal",):
            if c.get("legalities",{}).get("commander") in ("banned","not_legal","restricted"):errors.append(f"Not legal in Commander: {c['name']}")
            else:pending.append(f"Commander legality unknown: {c['name']}")
        if c.get("color_identity") is None:pending.append(f"Missing color identity: {c['name']}")
        elif not set(c["color_identity"])<=ci and all(metadata.get(x.casefold(),{}).get("color_identity") is not None for x in commanders):errors.append(f"Outside commander color identity: {c['name']}")
        if q>1 and "Basic" not in c.get("type_line","") and k not in {x.casefold() for x in allowed_repeats}:
            errors.append(f"Singleton exception not confirmed: {c['name']} x{q}")
        if not c.get("oracle_id"):pending.append(f"Oracle ID unavailable: {c['name']}")
    # Metadata review cannot substitute for ban list/commander exceptions, proxies, date, card guide.
    return {"status":"invalid" if errors else "pending" if pending else "metadata_pass","total":sum(names.values()),"colors":sorted(ci),"errors":errors,"pending":pending,"resolved":list(found.values()),"note":"metadata_pass is not verified; check current official rules, special commander permissions, proxy mapping, guide and strategic bracket."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("deck",type=Path);p.add_argument("metadata",type=Path);p.add_argument("--commander",action="append",required=True);p.add_argument("--allow-repeat",action="append",default=[]);p.add_argument("--commander-review",action="store_true");a=p.parse_args()
    raw=json.loads(a.metadata.read_text());cards=raw if isinstance(raw,list) else raw.get("data",[])
    result=verify(a.deck.read_text(encoding="utf-8-sig"),a.commander,cards,allowed_repeats=a.allow_repeat,commander_review=a.commander_review)
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result["status"]=="metadata_pass" else 1
if __name__=="__main__":raise SystemExit(main())
