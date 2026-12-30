"""Check every labelled pack for mistakes."""

import json
from pathlib import Path

PACKS = Path(__file__).parent / "data" / "dev"


def check(pack):
    """Return a list of problems found in one pack."""
    errors = []
    texts = {d["id"]: d["text"] for d in pack["documents"]}
    claim_ids = {c["id"] for c in pack["claims"]}

    for c in pack["claims"]:
        if c["text"] not in texts.get(c["doc"], ""):
            errors.append(f"{c['id']}: text not found in {c['doc']}")

    for g in pack["support_groups"]:
        if not g["premises"]:
            errors.append(f"{g['claim']}: empty support group")
        if g["claim"] in g["premises"]:
            errors.append(f"{g['claim']}: supports itself")
        for i in [g["claim"], *g["premises"]]:
            if i not in claim_ids:
                errors.append(f"{i}: unknown ID")
    return errors


if __name__ == "__main__":
    files = sorted(PACKS.glob("*/pack.json"))
    links = 0
    errors = []
    for file in files:
        pack = json.loads(file.read_text(encoding="utf-8"))
        links += sum(len(g["premises"]) for g in pack["support_groups"])
        errors += [f"{file.parent.name}: {e}" for e in check(pack)]
    print(*errors, sep="\n", end="\n" if errors else "")
    print(f"{len(files)} packs, {links} links, {len(errors)} errors")
    raise SystemExit(1 if errors else 0)