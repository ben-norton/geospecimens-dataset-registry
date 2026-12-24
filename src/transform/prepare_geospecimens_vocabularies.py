#!/usr/bin/env python3
"""Build datasets/geospecimens-vocabularies/data.csv from the SKOS vocabulary exports.

Usage:
    python src/transform/prepare_geospecimens_vocabularies.py            # write data.csv
    python src/transform/prepare_geospecimens_vocabularies.py --dry-run  # counts only

Input: datasets/geospecimens-vocabularies/sources/<vocabulary>.csv, one file per SKOS
concept scheme as vocab-processor exports it from kos.geospecimens.org (one row per
concept, 39 columns, the same header in every file), and vocabulary_inventory.csv,
which names the schemes (name, title, file, uri, version, concept_count ...).

Output: one table of concepts across the schemes, one row per concept, with the
scheme named in `vocabulary` (the inventory's `name`, the file stem), so the schemes can
be queried together or filtered by `vocabulary` (as datasets/rock-classifications does
with `classification_system`).

Transformations (all recorded in CHANGELOG.md):
  * the per-scheme files named in the inventory are stacked, in inventory order
  * an integer `id` (1..N) is prepended as the row key; the export's `id`, the concept's
    local identifier (unique only within its scheme), becomes `concept_id`
  * `vocabulary` is inserted after `id`
  * the UTF-8 byte order mark of the exports is dropped; surrounding whitespace stripped
  * nothing else is renamed or changed
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASET = REPO / "datasets" / "geospecimens-vocabularies"
SOURCES = DATASET / "sources"


def read(path: Path) -> tuple[list[str], list[dict]]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        rows = [{k.strip(): (v or "").strip() for k, v in r.items()} for r in reader]
        return [h.strip() for h in reader.fieldnames or []], rows


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    _, inventory = read(SOURCES / "vocabulary_inventory.csv")
    header: list[str] | None = None
    out_rows: list[dict] = []
    per_vocab = {}
    for entry in inventory:
        h, rows = read(SOURCES / entry["file"])
        if header is None:
            header = h
        elif h != header:
            raise SystemExit(f"{entry['file']}: header differs from {inventory[0]['file']}")
        if str(len(rows)) != entry.get("concept_count", str(len(rows))):
            print(f"note: {entry['file']} has {len(rows)} rows, the inventory says {entry['concept_count']}")
        per_vocab[entry["name"]] = len(rows)
        for r in rows:
            out_rows.append({"id": str(len(out_rows) + 1), "vocabulary": entry["name"],
                             "concept_id": r.pop("id"), **r})
    assert header is not None
    columns = ["id", "vocabulary", "concept_id"] + [c for c in header if c != "id"]
    uris = [r["uri"] for r in out_rows]
    if len(set(uris)) != len(uris):
        raise SystemExit("concept URIs are not unique across the schemes")
    print(f"rows: {len(out_rows)} in {len(per_vocab)} vocabularies: {per_vocab}")
    if dry:
        print("[dry run] nothing written")
        return 0
    out = DATASET / "data.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)
    print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
