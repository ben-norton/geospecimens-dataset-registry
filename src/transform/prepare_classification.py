#!/usr/bin/env python3
"""Normalize a mineral classification system export into the registry's shared
classification structure.

Every classification dataset (Dana, Strunz, Hey's, ...) shares the same base
columns, in this order, so they can be queried the same way and joined to each
other through mineral_name_uri:

    id            stable row key (unique)                     -> primary key
    code          notation in the scheme (e.g. 01.01.01.01)   -> NOT unique in every scheme
    rank          class | subclass | division | family | group | species ...
    label         name of the class/group/species (may be empty for unnamed groups)
    parent_id     id of the parent row                         -> self-referencing foreign key
    parent_code   code of the parent row (convenience; derived from parent_id)
    depth         0 for roots, parent.depth + 1 otherwise
    path          ids from the root to this row, '/'-separated (materialized path)
    mineral_name_uri  link to the mineral-names dataset (name_uri), when known

Scheme-specific columns (class, subclass, division, family, group, species
position codes, ideal_formula, mindat_uri, ...) follow the base columns and are
described in the dataset's dictionary.csv as extensions.

The tree is a recursive self join on parent_id -> id. The Table Schema declares
it as a self-referencing foreignKey, so `frictionless validate` checks that
every parent_id points at an existing id.

Usage:
    python src/transform/prepare_classification.py SOURCE.csv datasets/<id>/data.csv \
        --code-column dana_number --id-column term_guid \
        --link-column mineral_name_uri --drop term_guid

    python src/transform/prepare_classification.py SOURCE.csv datasets/<id>/data.csv \
        --code-column strunz_number --scheme strunz

If --id-column is not given, ids are deterministic UUID5 values derived from
(scheme, code, rank, label), so re-running on the same source gives the same ids.

Source must have: <code column>, rank, label, parent_number. The parent of a row
is the nearest *preceding* non-species row whose code equals parent_number; this
handles schemes where a code is reused (Dana 11.01 / 11.05). Ambiguities are
reported on stderr.
"""
from __future__ import annotations

import argparse
import csv
import sys
import uuid
from pathlib import Path

BASE = ["id", "code", "rank", "label", "parent_id", "parent_code", "depth", "path", "mineral_name_uri"]
NS = uuid.UUID("6ba7b811-9dad-11d1-80b4-00c04fd430c8")  # uuid.NAMESPACE_URL


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("output")
    ap.add_argument("--code-column", required=True, help="Source column holding the classification code")
    ap.add_argument("--scheme", help="Scheme slug used in generated ids (default: code column prefix)")
    ap.add_argument("--id-column", help="Source column to use as id (must be unique); otherwise ids are generated")
    ap.add_argument("--link-column", help="Source column holding the mineral-names URI (default: mineral_name_uri if present)")
    ap.add_argument("--drop", action="append", default=[], help="Source columns to omit from the output")
    ap.add_argument("--delimiter", default=",")
    args = ap.parse_args(argv)

    scheme = args.scheme or args.code_column.split("_")[0]
    with open(args.source, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh, delimiter=args.delimiter)
        rows = list(reader)
        src_cols = reader.fieldnames or []
    for col in (args.code_column, "rank", "label", "parent_number"):
        if col not in src_cols:
            raise SystemExit(f"source lacks required column {col!r}")
    link_col = args.link_column or ("mineral_name_uri" if "mineral_name_uri" in src_cols else None)

    # ids
    ids: list[str] = []
    seen: set[str] = set()
    for r in rows:
        if args.id_column:
            i = r[args.id_column].strip()
        else:
            i = str(uuid.uuid5(NS, f"geospecimens:{scheme}:{r[args.code_column]}|{r['rank']}|{r['label']}"))
        if not i or i in seen:
            raise SystemExit(f"duplicate or empty id for row {r}")
        seen.add(i)
        ids.append(i)

    # parents: nearest preceding non-species row with matching code
    last_by_code: dict[str, int] = {}
    count_by_code: dict[str, int] = {}
    parent_idx: list[int | None] = []
    ambiguous = 0
    for n, r in enumerate(rows):
        p = r["parent_number"].strip()
        if p:
            if p not in last_by_code:
                raise SystemExit(f"row {n + 2}: parent code {p!r} not found before it")
            if count_by_code[p] > 1:
                ambiguous += 1
            parent_idx.append(last_by_code[p])
        else:
            parent_idx.append(None)
        if r["rank"] != "species":
            code = r[args.code_column].strip()
            last_by_code[code] = n
            count_by_code[code] = count_by_code.get(code, 0) + 1

    depth: list[int] = []
    path: list[str] = []
    for n in range(len(rows)):
        p = parent_idx[n]
        if p is None:
            depth.append(0)
            path.append(ids[n])
        else:
            depth.append(depth[p] + 1)
            path.append(path[p] + "/" + ids[n])

    drop = set(args.drop) | {args.code_column, "rank", "label", "parent_number"}
    if args.id_column:
        drop.add(args.id_column)
    if link_col:
        drop.add(link_col)
    ext_cols = [c for c in src_cols if c not in drop]

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(BASE + ext_cols)
        for n, r in enumerate(rows):
            p = parent_idx[n]
            w.writerow([
                ids[n], r[args.code_column].strip(), r["rank"].strip(), r["label"].strip(),
                ids[p] if p is not None else "", rows[p][args.code_column].strip() if p is not None else "",
                depth[n], path[n], (r.get(link_col) or "").strip() if link_col else "",
            ] + [r.get(c, "") for c in ext_cols])

    roots = sum(1 for p in parent_idx if p is None)
    print(f"{out}: {len(rows)} rows, {roots} roots, max depth {max(depth)}, extension columns {ext_cols}")
    if ambiguous:
        print(f"warning: {ambiguous} rows had a parent code shared by several rows; nearest preceding row was used", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
