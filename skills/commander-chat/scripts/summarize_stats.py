#!/usr/bin/env python3
"""Summarize eligible game outcomes, keeping modes separate; private ledger only."""
import argparse,collections,json
from pathlib import Path
def summarize(records, *, context=None, format_=None, difficulty=None):
    seen=set(); rows=[]; excluded=0
    for r in records:
        mid=r.get("match_id")
        if not mid or mid in seen:raise ValueError("Missing or duplicated match_id; reconcile ledger before reporting")
        seen.add(mid)
        if r.get("status")!="completed" or r.get("fixture") or r.get("outcome") not in ("win","loss","draw"):excluded+=1;continue
        if context and r.get("context")!=context:continue
        if format_ and r.get("format")!=format_:continue
        if difficulty and r.get("difficulty")!=difficulty:continue
        rows.append(r)
    def agg(items):
        c=collections.Counter(r["outcome"] for r in items);n=len(items)
        turns=[r["end_turn"] for r in items if type(r.get("end_turn")) is int]
        observed=[r for r in items if type(r.get("triggers_recalled")) is int and type(r.get("triggers_assisted")) is int]
        tr=sum(r["triggers_recalled"] for r in observed);ta=sum(r["triggers_assisted"] for r in observed)
        issues=collections.Counter(t for r in items for t in set(r.get("difficulty_tags",[])))
        return {"n":n,"wins":c["win"],"losses":c["loss"],"draws":c["draw"],"win_rate":round(c["win"]/n,4) if n else None,"small_sample":n<5,"mean_end_turn":round(sum(turns)/len(turns),2) if turns else None,"turn_observations":len(turns),"trigger_recall_rate":round(tr/(tr+ta),4) if tr+ta else None,"trigger_observations":len(observed),"difficulty_tags":dict(issues)}
    keys=collections.defaultdict(list); bydeck=collections.defaultdict(list);byopp=collections.defaultdict(list);bystyle=collections.defaultdict(list);bybracket=collections.defaultdict(list);bymonth=collections.defaultdict(list); bymatchup=collections.defaultdict(list); bytag=collections.defaultdict(list); byfinish=collections.defaultdict(list); byrelative=collections.defaultdict(list)
    for r in rows:
        segment="|".join([r["context"],r["format"],r.get("difficulty") or "unknown"])
        keys[segment].append(r)
        d=r["player_deck"]; bydeck[(segment,d["id"],d["version"])].append(r)
        bymonth[(segment,r["date"][:7])].append(r)
        mine=d.get("bracket")
        other=[o.get("bracket") for o in r.get("opponents",[])]
        if mine is None or not other or any(b is None for b in other):relative="unknown"
        elif min(other)<mine<max(other):relative="mixed_above_and_below"
        elif max(other)>mine:relative="higher_opponent"
        elif min(other)<mine:relative="lower_opponent"
        else:relative="same_estimated_bracket"
        byrelative[(segment,relative)].append(r)
        oppkeys={(o["id"],o["version"]) for o in r.get("opponents",[])}
        for k in oppkeys:
            byopp[(segment,*k)].append(r)
            bymatchup[(segment,d["id"],d["version"],*k)].append(r)
        for t in {t for o in r.get("opponents",[]) for t in o.get("tags",[])}:bytag[(segment,t)].append(r)
        if r.get("end_condition"):byfinish[(segment,r["end_condition"])].append(r)
        for s in {o.get("style") for o in r.get("opponents",[]) if o.get("style")}:bystyle[(segment,s)].append(r)
        for b in {o.get("bracket") for o in r.get("opponents",[]) if o.get("bracket") is not None}:bybracket[(segment,str(b))].append(r)
    def table(groups):return [{"key":list(k) if isinstance(k,tuple) else [k],**agg(v)} for k,v in sorted(groups.items())]
    return {"eligible_count":len(rows),"excluded_non_outcomes":excluded,"segments":table(keys),"by_deck_version":table(bydeck),"opponent_presence":table(byopp),"matchups":table(bymatchup),"opponent_tags":table(bytag),"end_condition":table(byfinish),"opponent_style":table(bystyle),"opponent_bracket":table(bybracket),"relative_bracket":table(byrelative),"by_month":table(bymonth),"note":"Multiplayer opponent groups reflect presence at table, never head-to-head. N<5 exploratory. Relative brackets are contextual estimates, not evidence of causation."}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("ledger",type=Path);p.add_argument("--context");p.add_argument("--format");p.add_argument("--difficulty");a=p.parse_args()
    print(json.dumps(summarize(json.loads(a.ledger.read_text())["matches"],context=a.context,format_=a.format,difficulty=a.difficulty),ensure_ascii=False,indent=2))
if __name__=="__main__":main()
