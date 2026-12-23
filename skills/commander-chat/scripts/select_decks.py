#!/usr/bin/env python3
"""Match legally reviewed catalog entries and select distinct decks uniformly, no silent filter relaxation."""
import argparse,json,secrets
from pathlib import Path
from prepare_lobby import ready,suggested

def filt(entries, *, bracket=None, origin=None, style=None, tags=(), colors=(), theme=None, commander=None, exclude=(), rules_version=None, count=1, random_choice=True):
    ex=set(exclude)
    if not 1<=count<=4:raise ValueError("count must be 1..4")
    out=[]
    for e in entries:
        b=e.get("bracket_assessment",{})
        # Require known legal lists for random selection; bracket is optional.
        # Older verified fixture/entry without validation map remains supported.
        if not (ready(e) or ("validation" not in e and e.get("status")=="verified")):continue
        # An explicit origin/Bracket filter may select a curated non-default version.
        curated=e.get("source_filters",{}).get("matchmaking_preferred") is True
        if not e.get("active") and not (curated and (origin is not None or bracket is not None)):continue
        if e["id"] in ex or (bracket is not None and (not rules_version or b.get("rule_snapshot")!=rules_version)):continue
        if bracket is not None and suggested(e)!=bracket:continue
        if origin and e.get("origin_type")!=origin:continue
        if style and style not in ([e.get("primary_style")]+e.get("secondary_styles",[])):continue
        if not set(tags)<=set(e.get("tags",[])):continue
        if colors and set(colors)!=set(e.get("colors",[])):continue
        if theme and theme.casefold() not in [t.casefold() for t in e.get("themes",[])]:continue
        if commander and commander.casefold() not in [c.casefold() for c in e.get("commanders",[])]:continue
        out.append(e)
    # Group by family before the random draw; multiple versions never add weight.
    groups={}
    for e in out:groups.setdefault(e["id"],[]).append(e)
    unique=[]
    for family, versions in groups.items():
        active=[e for e in versions if e.get("active")]
        if len(active)>1:
            return {"status":"catalog_error","reason":"Mais de uma versão ativa para mesmo deck","eligible":len(groups),"selected":[]}
        if active:unique.append(active[0])
        elif len(versions)==1:unique.append(versions[0])
        else:
            # Multiple curated variants: uniformly select one version *inside* family, not as independent decks.
            unique.append(secrets.SystemRandom().choice(versions) if random_choice else sorted(versions,key=lambda e:e["version"])[0])
    out=unique
    if len(out)<count:return {"status":"insufficient","eligible":len(out),"requested":count,"selected":[]}
    selected=secrets.SystemRandom().sample(out,count) if random_choice else out
    return {"status":"ok","eligible":len(out),"requested":count,"selected":selected}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("catalog",type=Path);p.add_argument("--bracket",type=int,choices=range(1,6));p.add_argument("--origin");p.add_argument("--style");p.add_argument("--tag",action="append",default=[]);p.add_argument("--color",action="append",default=[]);p.add_argument("--theme");p.add_argument("--commander");p.add_argument("--exclude",action="append",default=[]);p.add_argument("--count",type=int,default=1);p.add_argument("--rules-version",help="Snapshot oficial verificado nesta sessão");p.add_argument("--list",action="store_true");a=p.parse_args()
    result=filt(json.loads(a.catalog.read_text())["entries"],bracket=a.bracket,origin=a.origin,style=a.style,tags=a.tag,colors=a.color,theme=a.theme,commander=a.commander,exclude=a.exclude,count=a.count,rules_version=a.rules_version,random_choice=not a.list)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0 if result["status"]=="ok" else 1
if __name__=="__main__":raise SystemExit(main())
