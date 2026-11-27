"""Select engine-checkable draft translations and queue editorial work."""

import argparse
from collections import Counter
import json
from pathlib import Path

from catalog import read_items
from draft_llm import validate
from patch import atomic_write


def merge(catalog, proposal_files, output, queue):
    entries = {}
    references = Counter()
    for item in read_items(catalog):
        if item["confidence"] != "visible" or item["language"] not in ("en", "mixed"):
            continue
        if item["source"].lstrip().startswith((">>", "(dev)")):
            continue
        key = item["sha256"]
        entries.setdefault(key, item)
        references[key] += 1

    selected = {}
    rejection = {}
    stats = Counter()
    for proposals in proposal_files:
        for record in read_items(proposals):
            key = record["sha256"]
            if key in selected or key not in entries:
                continue
            value = record.get("translation")
            if not isinstance(value, str):
                rejection.setdefault(key, record.get("reason") or "needs-manual")
                continue
            reason = validate(entries[key]["source"], value)
            if reason:
                rejection.setdefault(key, reason)
                continue
            selected[key] = {"sha256": key, "translation": value, "status": "draft"}
            stats[proposals.name] += 1

    atomic_write(output, "".join(json.dumps(item, ensure_ascii=False) + "\n"
                                 for item in selected.values()).encode("utf-8"))
    rows = []
    for key in sorted(entries, key=lambda key: (key in selected, -references[key], entries[key]["file"], entries[key]["id"])):
        row = entries[key]
        rows.append({
            **row,
            "references": references[key],
            "proposal": selected[key]["translation"] if key in selected else None,
            "reason": "editorial-review" if key in selected else rejection.get(key, "not-drafted"),
        })
    atomic_write(queue, "".join(json.dumps(row, ensure_ascii=False) + "\n"
                                for row in rows).encode("utf-8"))
    print(f"Visible fragments: {sum(references.values())}; unique: {len(entries)}")
    print(f"Draft candidates: {len(selected)}; visible references: {sum(references[key] for key in selected)}")
    print(f"Without a validated draft: {len(entries) - len(selected)}")
    print(f"Sources: {dict(stats)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalog", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("queue", type=Path)
    parser.add_argument("proposals", type=Path, nargs="+", help="Proposal files in descending priority")
    args = parser.parse_args()
    if args.output.resolve() == args.queue.resolve() or args.output.resolve() == args.catalog.resolve():
        raise ValueError("Use independent output paths")
    merge(args.catalog, args.proposals, args.output, args.queue)


if __name__ == "__main__":
    main()
