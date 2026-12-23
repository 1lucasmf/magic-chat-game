#!/usr/bin/env python3
"""Package the current public catalogue, only exact lists and compact index."""
import argparse, json, shutil
from pathlib import Path
from prepare_lobby import build_index, load_catalog, sha_bytes

def build(root, destination):
    catalog, revision = load_catalog(root / "decks/catalog.json")
    index = build_index(catalog, revision)
    verified = []
    for e in index["entries"]:
        src = (root / e["deck_txt"]).resolve()
        if not src.is_relative_to(root.resolve()) or sha_bytes(src.read_bytes()) != e["sha256"]:
            raise ValueError(f"Invalid deck path or hash: {e['id']}/{e['version']}")
        verified.append((src, e["deck_txt"]))
    dest = destination.resolve()
    if dest == root.resolve():
        raise ValueError("Snapshot must not overwrite the repository")
    for src, relative in verified:
        target = dest / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)
    path = dest / "decks/lobby-index.json"
    path.write_text(json.dumps(index, ensure_ascii=False, separators=(",", ":"))+"\n")
    return len(verified)

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("root", type=Path)
    p.add_argument("destination", type=Path)
    a = p.parse_args()
    print(f"{build(a.root, a.destination)} exact deck lists packaged.")
