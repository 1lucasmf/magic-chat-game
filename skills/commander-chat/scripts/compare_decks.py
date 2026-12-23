#!/usr/bin/env python3
"""Detect duplicates and versions without caring about TXT line order."""
import argparse, collections, hashlib, json, re, unicodedata
from pathlib import Path

def key(name):
    return re.sub(r'\s+', ' ', unicodedata.normalize('NFC',name).strip()).casefold()

def signature(rows, commanders, alias_to_oracle=None):
    """Use canonical Oracle names; optionally map confirmed aliases to Oracle IDs."""
    ids=alias_to_oracle or {}
    ident=lambda n:ids.get(key(n), key(n))
    quantities=collections.Counter()
    for name, count in rows:
        if type(count) != int or count < 1: raise ValueError('Invalid quantity')
        quantities[ident(name)]+=count
    content=sorted(quantities.items())
    roles=sorted(ident(n) for n in commanders)
    digest=lambda v: hashlib.sha256(json.dumps(v,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    return {'list_fingerprint':digest([content,roles]), 'composition_fingerprint':digest(content), 'commander_fingerprint':digest(roles)}

def read_txt(text):
    for line in text.splitlines():
        if not line.strip():continue
        m=re.fullmatch(r'([1-9]\d*)\s+(\S.*)',line.strip())
        if not m:raise ValueError(f'Invalid TXT line: {line}')
        yield m[2],int(m[1])

def compare(candidate, existing):
    exact=[];same_cards=[];same_commanders=[]
    for e in existing:
        fp=e['fingerprints']
        item={k:e[k] for k in ('id','version')}
        if fp['list_fingerprint']==candidate['list_fingerprint']:exact.append(item)
        elif fp['composition_fingerprint']==candidate['composition_fingerprint']:same_cards.append(item)
        elif fp['commander_fingerprint']==candidate['commander_fingerprint']:same_commanders.append(item)
    return {'exact_duplicate':exact,'same_composition_other_commanders':same_cards,'same_commanders_other_composition':same_commanders}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('catalog',type=Path);p.add_argument('deck',type=Path)
    p.add_argument('--commander',action='append',required=True)
    a=p.parse_args();root=a.catalog.resolve().parent.parent
    existing=[]
    for e in json.loads(a.catalog.read_text())['entries']:
        existing.append(dict(id=e['id'],version=e['version'],fingerprints=signature(read_txt((root/e['deck_txt']).read_text()),e['commanders'])))
    print(json.dumps(compare(signature(read_txt(a.deck.read_text()),a.commander),existing),ensure_ascii=False,indent=2))
if __name__=='__main__':main()
