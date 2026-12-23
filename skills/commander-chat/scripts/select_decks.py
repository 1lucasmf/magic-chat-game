#!/usr/bin/env python3
"""Match verified catalog entries and select distinct decks uniformly, no silent filter relaxation."""
import argparse,json,secrets
from pathlib import Path

def filt(entries, *, bracket=None, origin=None, style=None, tags=(), colors=(), theme=None, commander=None, exclude=(), rules_version=None, count=1, random_choice=True):
    ex=set(exclude)
    if not 1<=count<=4:raise ValueError("count must be 1..4")
    out=[]
    for e in entries:
        b=e.get("bracket_assessment",{})
        # Eligibility requires validated list, reviewed bracket and one explicitly preferred version.
        if e.get("status")!="verified" or not e.get("active") or b.get("status")!="confirmed":continue
        if e["id"] in ex or (rules_version and b.get("rule_snapshot")!=rules_version):continue
        if bracket is not None and b.get("estimated_bracket")!=bracket:continue
        if origin and e.get("origin_type")!=origin:continue
        if style and style not in ([e.get("primary_style")]+e.get("secondary_styles",[])):continue
        if not set(tags)<=set(e.get("tags",[])):continue
        if colors and set(colors)!=set(e.get("colors",[])):continue
        if theme and theme.casefold() not in [t.casefold() for t in e.get("themes",[])]:continue
        if commander and commander.casefold() not in [c.casefold() for c in e.get("commanders",[])]:continue
        out.append(e)
    ids=[e["id"] for e in out]
    if len(ids)!=len(set(ids)):
        return {"status":"catalog_error","reason":"Mais de uma versão ativa para mesmo deck","eligible":len(out),"selected":[]}
    if len(out)<count:return {"status":"insufficient","eligible":len(out),"requested":count,"selected":[]}
    selected=secrets.SystemRandom().sample(out,count) if random_choice else out
    return {"status":"ok","eligible":len(out),"requested":count,"selected":selected}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("catalog",type=Path);p.add_argument("--bracket",type=int,choices=range(1,6));p.add_argument("--origin");p.add_argument("--style");p.add_argument("--tag",action="append",default=[]);p.add_argument("--color",action="append",default=[]);p.add_argument("--theme");p.add_argument("--commander");p.add_argument("--exclude",action="append",default=[]);p.add_argument("--count",type=int,default=1);p.add_argument("--rules-version",required=True,help="Snapshot oficial verificado nesta sessão");p.add_argument("--list",action="store_true");a=p.parse_args()
    result=filt(json.loads(a.catalog.read_text())["entries"],bracket=a.bracket,origin=a.origin,style=a.style,tags=a.tag,colors=a.color,theme=a.theme,commander=a.commander,exclude=a.exclude,count=a.count,rules_version=a.rules_version,random_choice=not a.list)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]=="ok" else 1
if __name__=="__main__":raise SystemExit(main())
