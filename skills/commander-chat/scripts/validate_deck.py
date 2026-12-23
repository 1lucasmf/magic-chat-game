#!/usr/bin/env python3
"""Validate canonical deck TXT structure; no Oracle or legality checking."""
import argparse
import collections
import json
import re
from pathlib import Path

BASICS = {"plains","island","swamp","mountain","forest","wastes","snow-covered plains","snow-covered island","snow-covered swamp","snow-covered mountain","snow-covered forest"}

def validate(path, commanders, allowed=(), expected=100):
    errors, entries = [], collections.Counter()
    names = {}
    for i, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not raw.strip():
            continue
        m = re.fullmatch(r"([1-9]\d*)\s+(\S.*)", raw.strip())
        if not m:
            errors.append(f"Linha {i}: use quantidade e nome original; sem comentários.")
            continue
        qty, name = int(m[1]), m[2].strip()
        key = name.casefold()
        if key in entries:
            errors.append(f"Linha {i}: nome repetido em mais de uma linha: {name}")
        entries[key] += qty
        names[key] = name
    exceptions = BASICS | {x.casefold() for x in allowed}
    for key, qty in entries.items():
        if qty > 1 and key not in exceptions:
            errors.append(f"Repetição sem exceção explícita: {names[key]} ({qty})")
    if sum(entries.values()) != expected:
        errors.append(f"Total {sum(entries.values())}; esperado {expected}.")
    if len(commanders) != len(set(x.casefold() for x in commanders)):
        errors.append("Comandantes duplicados.")
    for commander in commanders:
        if entries[commander.casefold()] != 1:
            errors.append(f"Comandante deve constar exatamente 1 vez: {commander}")
    return {"valid_structure": not errors, "total": sum(entries.values()), "distinct_cards": len(names), "commanders": commanders, "errors": errors, "not_checked": ["Oracle", "identidade de cor", "legalidade vigente", "parceria/comandantes permitidos", "exceções fornecidas", "Bracket", "texto PT-BR"]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deck", type=Path)
    parser.add_argument("--commander", action="append", required=True)
    parser.add_argument("--allow-repeat", action="append", default=[], help="Nome com exceção de singleton previamente verificada")
    parser.add_argument("--expected", type=int, default=100)
    args = parser.parse_args()
    if args.expected <= 0:
        parser.error("expected deve ser positivo")
    result = validate(args.deck, args.commander, args.allow_repeat, args.expected)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["valid_structure"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
