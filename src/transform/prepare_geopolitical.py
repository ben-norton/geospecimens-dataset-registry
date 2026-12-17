#!/usr/bin/env python3
"""Build datasets/geopolitical/data.csv from the three GeoSpecimens registry exports.

Usage:
    python src/transform/prepare_geopolitical.py

Input (newest of each in datasets/geopolitical/sources/):
    countries_*.csv                 ISO 3166-1 countries: iso_en_name, bgn_name, iso3166_a2, iso3166_a3
    first_order_divisions_*.csv     first-order administrative divisions with their type and country codes
    second_order_divisions_*.csv    second-order divisions (United States only in the current export)

Output: one table of geopolitical units, one row per unit at any level, linked
by parent_id (second-order -> first-order -> country), so the three levels can
be queried together or filtered by `level`.

Transformations (all recorded in CHANGELOG.md):
  * the three exports are stacked into one table with a `level` column
  * `id` is a sequential integer (countries first, then first-order, then
    second-order, each in source order); `parent_id` is the id of the country
    (for first-order rows) or of the first-order division matched by name and
    type within the country (for second-order rows)
  * exact duplicate rows are dropped (one in the first-order export)
  * double-encoded text (UTF-8 bytes read as Latin-1, e.g. "DoÃ±a Ana") is
    repaired (17 values in the second-order export)
  * surrounding whitespace is stripped; output is UTF-8, LF, header row
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASET = REPO / "datasets" / "geopolitical"
SOURCES = DATASET / "sources"

COLUMNS = ["id", "level", "name", "unit_type", "parent_id", "iso3166_a2", "iso3166_a3",
           "country_name", "country_bgn_name", "first_order_division", "first_order_division_type"]


def newest(prefix: str) -> Path:
    c = sorted(SOURCES.glob(f"{prefix}_*.csv"))
    if not c:
        raise SystemExit(f"no {prefix}_*.csv in {SOURCES}")
    return c[-1]


def repair(v: str) -> str:
    """Undo UTF-8 text that was decoded as Latin-1 and re-encoded ("DoÃ±a" -> "Doña")."""
    if v.isascii():
        return v
    try:
        fixed = v.encode("latin-1").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return v
    return fixed


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return [{k: repair((v or "").strip()) for k, v in r.items()} for r in csv.DictReader(fh)]


def main() -> int:
    c_src, f_src, s_src = newest("countries"), newest("first_order_divisions"), newest("second_order_divisions")
    countries, first, second = read(c_src), read(f_src), read(s_src)

    rows: list[dict] = []
    nid = 0

    def add(**kw) -> int:
        nonlocal nid
        nid += 1
        row = {c: "" for c in COLUMNS}
        row.update(kw, id=str(nid))
        rows.append(row)
        return nid

    country_id: dict[str, int] = {}
    country_by_a2: dict[str, dict] = {}
    for c in countries:
        country_by_a2[c["iso3166_a2"]] = c
        country_id[c["iso3166_a2"]] = add(level="country", name=c["iso_en_name"], unit_type="Country",
                                          iso3166_a2=c["iso3166_a2"], iso3166_a3=c["iso3166_a3"],
                                          country_name=c["iso_en_name"], country_bgn_name=c["bgn_name"])

    first_id: dict[tuple[str, str, str], int] = {}
    seen: set[tuple] = set()
    dropped = 0
    for f in first:
        key = (f["iso3166_a2"], f["first_order_division"], f["first_order_division_type"])
        if key in seen:
            dropped += 1
            continue
        seen.add(key)
        c = country_by_a2[f["iso3166_a2"]]
        first_id[key] = add(level="first_order_division", name=f["first_order_division"],
                            unit_type=f["first_order_division_type"], parent_id=str(country_id[f["iso3166_a2"]]),
                            iso3166_a2=f["iso3166_a2"], iso3166_a3=f["iso3166_a3"],
                            country_name=c["iso_en_name"], country_bgn_name=c["bgn_name"],
                            first_order_division=f["first_order_division"],
                            first_order_division_type=f["first_order_division_type"])

    unmatched = []
    for s in second:
        key = (s["iso3166_a2"], s["first_order_division"], s["first_order_division_type"])
        if key not in first_id:
            unmatched.append(key)
            continue
        c = country_by_a2[s["iso3166_a2"]]
        add(level="second_order_division", name=s["second_order_division"], unit_type=s["second_order_division_type"],
            parent_id=str(first_id[key]), iso3166_a2=s["iso3166_a2"], iso3166_a3=s["iso3166_a3"],
            country_name=c["iso_en_name"], country_bgn_name=c["bgn_name"],
            first_order_division=s["first_order_division"], first_order_division_type=s["first_order_division_type"])
    if unmatched:
        raise SystemExit(f"{len(unmatched)} second-order rows have no first-order parent: {unmatched[:5]}")

    out = DATASET / "data.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {out.relative_to(REPO)}: {len(rows)} rows "
          f"({len(countries)} countries, {len(first) - dropped} first-order, {len(second)} second-order; "
          f"{dropped} duplicate first-order row(s) dropped)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
