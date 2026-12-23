#!/usr/bin/env python3
"""Normalize a supplied/exported EDHREC or plain list, without manufacturing cards or inferring commander."""
import argparse, collections, hashlib, json, re
from pathlib import Path
SECTION=re.compile(r"^\s*(?:#{1,6}\s*)?(Commander|Commanders|Creatures?|Instants?|Sorcery|Sorceries|Artifacts?|Enchantments?|Planeswalkers?|Lands?|Battles?|Deck|Mainboard)\s*(?:\(\d+\))?\s*:?\s*$",re.I)

def normalize(raw, supplied_commanders=()):
    counts=collections.OrderedDict(); names={}; discovered=[]; section=None;errors=[]
    for i,line in enumerate(raw.splitlines(),1):
        s=line.strip()
        if not s:continue
        m=SECTION.fullmatch(s)
        if m:section=m[1].casefold();continue
        m=re.fullmatch(r"(?:[-*]\s+)?([1-9]\d*)[xX]?\s+(\S.*)",s)
        if not m:errors.append(f"Linha {i} não reconhecida: {s}");continue
        n=int(m[1]);name=m[2].strip();k=name.casefold()
        counts[k]=counts.get(k,0)+n;names.setdefault(k,name)
        if section in ("commander","commanders"):discovered.append(name)
    cmds=list(supplied_commanders) or discovered
    if supplied_commanders and discovered and {x.casefold() for x in supplied_commanders}!={x.casefold() for x in discovered}:errors.append("Comandantes fornecidos não correspondem à seção Commander.")
    if not cmds:errors.append("Informar comandante(s); não inferir pela primeira carta.")
    if len(cmds)!=len(set(c.casefold() for c in cmds)):errors.append("Comandantes repetidos.")
    for c in cmds:
        if counts.get(c.casefold())!=1:errors.append(f"Comandante ausente ou repetido: {c}")
    if sum(counts.values())!=100:errors.append(f"Total {sum(counts.values())}, esperado 100.")
    order=list(dict.fromkeys([c.casefold() for c in cmds]+list(counts)))
    normalized="".join(f"{counts[k]} {names[k]}\n" for k in order if k in counts)
    return {"status":"pending" if errors else "normalized","count":sum(counts.values()),"commanders":cmds,"errors":errors,"txt":normalized if not errors else None,"sha256":hashlib.sha256(normalized.encode()).hexdigest() if not errors else None}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("source",type=Path);p.add_argument("--commander",action="append",default=[]);p.add_argument("--out",type=Path);a=p.parse_args()
    r=normalize(a.source.read_text(encoding="utf-8-sig"),a.commander)
    if a.out and r["txt"] is not None:a.out.write_text(r["txt"],encoding="utf-8")
    print(json.dumps(r,ensure_ascii=False,indent=2));return 0 if r["status"]=="normalized" else 1
if __name__=="__main__":raise SystemExit(main())
