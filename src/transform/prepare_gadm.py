#!/usr/bin/env python3
"""Build datasets/gadm/data.csv from the four GADM 4.1 level exports.

Usage:
    python src/transform/prepare_gadm.py            # write data.csv
    python src/transform/prepare_gadm.py --dry-run  # counts only, write nothing

Input (datasets/gadm/sources/, one CSV per administrative level, as exported from the
GADM 4.1 geopackage by the ch-geo-portal pipeline):
    gadm410_adm0.csv   fid, gadm_id, name
    gadm410_adm1.csv   fid, country_gadm_id, country_name, gadm_id, name,
                       first_order_division_type, first_order_division_eng_type, iso_code, alt_name_2
    gadm410_adm2.csv   ... first_order_division_gadm_id, first_order_division_name, gadm_id, name,
                       alt_name, second_order_division_type, second_order_division_eng_type
    gadm410_adm3.csv   ... second_order_division_gadm_id, second_order_division_name, gadm_id, name,
                       alt_name, third_order_division_type, third_order_division_eng_type

Output: one table of administrative units, one row per unit at any level, linked by
parent_id (level 3 -> 2 -> 1 -> 0), so the four levels can be queried together or
filtered by `level`. Same design as datasets/geopolitical.

Transformations (all recorded in CHANGELOG.md):
  * the four exports are stacked into one table with a `level` column (0-3)
  * `id` is the GADM identifier (GID_n); `parent_id` the GID of the containing unit
    from the export's parent column, or derived from the id's own structure where the
    export says NA (CHE.1.2_1 -> CHE.1_1)
  * placeholder rows whose id is NA or ? are dropped and counted
  * the export's NA (no value) becomes an empty cell; surrounding whitespace is stripped
  * the per-level column names are unified: type / type_en / alt_names
  * output is UTF-8, LF, header row
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASET = REPO / "datasets" / "gadm"
SOURCES = DATASET / "sources"

COLUMNS = ["id", "level", "name", "alt_names", "type", "type_en", "iso_code",
           "parent_id", "country_id", "country_name", "source_fid"]
PLACEHOLDERS = {"NA", "?", ""}

#: per level: (parent column, type column, english type column, alternate names column)
LEVELS = {
    0: (None, None, None, None),
    1: ("country_gadm_id", "first_order_division_type", "first_order_division_eng_type", "alt_name_2"),
    2: ("first_order_division_gadm_id", "second_order_division_type", "second_order_division_eng_type", "alt_name"),
    3: ("second_order_division_gadm_id", "third_order_division_type", "third_order_division_eng_type", "alt_name"),
}


def clean(v: str | None) -> str:
    v = (v or "").strip()
    return "" if v == "NA" else v


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def derived_parent(gid: str) -> str:
    """CHE.1.2_1 -> CHE.1_1; CHE.1_1 -> CHE; CHE -> ''."""
    m = re.match(r"^([A-Z]{3})((?:\.\d+)*)_\d+$", gid)
    if not m:
        return ""
    head, idx = m.group(1), m.group(2).split(".")[1:]
    if len(idx) <= 1:
        return head
    return head + "." + ".".join(idx[:-1]) + "_1"


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv

    rows: list[dict] = []
    dropped: list[tuple[int, str]] = []
    counts = {}
    for level, (parent_col, type_col, eng_col, alt_col) in LEVELS.items():
        src = SOURCES / f"gadm410_adm{level}.csv"
        if not src.exists():
            raise SystemExit(f"missing {src}")
        n = 0
        for r in read(src):
            gid = (r.get("gadm_id") or "").strip()
            if gid in PLACEHOLDERS:
                dropped.append((level, r.get("fid", "")))
                continue
            n += 1
            country_id = gid if level == 0 else clean(r.get("country_gadm_id"))
            rows.append({
                "id": gid,
                "level": str(level),
                "name": clean(r.get("name")),
                "alt_names": "|".join(p.strip() for p in clean(r.get(alt_col)).split("|") if p.strip()) if alt_col else "",
                "type": clean(r.get(type_col)) if type_col else "",
                "type_en": clean(r.get(eng_col)) if eng_col else "",
                "iso_code": clean(r.get("iso_code")) if level == 1 else "",
                "parent_id": clean(r.get(parent_col)) if parent_col else "",
                "country_id": country_id,
                "country_name": clean(r.get("name")) if level == 0 else clean(r.get("country_name")),
                "source_fid": clean(r.get("fid")),
            })
        counts[level] = n

    ids = {r["id"] for r in rows}
    if len(ids) != len(rows):
        raise SystemExit("ids are not unique after dropping the placeholder rows")
    repaired, orphans = [], []
    for r in rows:
        if r["level"] == "0":
            continue
        if r["parent_id"] in PLACEHOLDERS or r["parent_id"] not in ids:
            guess = derived_parent(r["id"])
            if guess in ids:
                repaired.append((r["id"], r["parent_id"] or "NA", guess))
                r["parent_id"] = guess
            else:
                orphans.append((r["id"], r["parent_id"]))
                r["parent_id"] = ""

    print(f"rows: {len(rows)} ({', '.join(f'level {k}: {v}' for k, v in counts.items())})")
    print(f"placeholder rows dropped: {len(dropped)} {dropped}")
    print(f"parent ids derived from the id: {len(repaired)} {repaired}")
    print(f"units without a parent in the table: {len(orphans)} {orphans[:10]}")
    print(f"level-1 rows with an ISO 3166-2 code: {sum(1 for r in rows if r['iso_code'])}")
    print(f"rows with alternate names: {sum(1 for r in rows if r['alt_names'])}")
    if dry:
        print("[dry run] nothing written")
        return 0

    out = DATASET / "data.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
