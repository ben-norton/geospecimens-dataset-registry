#!/usr/bin/env python3
"""Build datasets/world-countries/data.csv from the world_countries export.

Usage:
    python src/transform/prepare_world_countries.py            # write data.csv
    python src/transform/prepare_world_countries.py --dry-run  # counts only

Input: datasets/world-countries/sources/world.csv, the `world.csv` of
https://github.com/stefangabos/world_countries (data/countries/_combined/world.csv):
the 249 ISO 3166-1 countries, territories and areas with the numeric code (`d`), the
alpha-2 and alpha-3 codes and the short name in 37 languages, one column per language.

Transformations (all recorded in CHANGELOG.md):
  * columns renamed: d -> iso3166_numeric, alpha2 -> iso3166_a2, alpha3 -> iso3166_a3
    (the names datasets/geopolitical uses), zh-tw -> zh_tw (a hyphen is not allowed in
    a field name); the 36 other language columns keep their ISO 639-1 code as the name
  * the alpha-2 and alpha-3 codes are written in upper case (ISO form; the source has them
    in lower case)
  * surrounding whitespace is stripped; output is UTF-8, LF, header row
  * no value is translated, added or removed
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASET = REPO / "datasets" / "world-countries"
SOURCE = DATASET / "sources" / "world.csv"

RENAME = {"d": "iso3166_numeric", "alpha2": "iso3166_a2", "alpha3": "iso3166_a3", "zh-tw": "zh_tw"}
UPPER = {"iso3166_a2", "iso3166_a3"}


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry = "--dry-run" in argv
    with SOURCE.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        header = [RENAME.get(h.strip(), h.strip()) for h in next(reader)]
        rows = []
        for raw in reader:
            row = [v.strip() for v in raw]
            rows.append([v.upper() if header[i] in UPPER else v for i, v in enumerate(row)])
    for col in ("iso3166_numeric", "iso3166_a2", "iso3166_a3"):
        i = header.index(col)
        values = [r[i] for r in rows]
        if len(set(values)) != len(values):
            raise SystemExit(f"{col} is not unique")
    languages = [h for h in header if h not in ("iso3166_numeric", "iso3166_a2", "iso3166_a3")]
    print(f"rows: {len(rows)}; languages: {len(languages)} ({', '.join(languages)})")
    empty = {h: sum(1 for r in rows if not r[i]) for i, h in enumerate(header)}
    print("empty cells per column:", {k: v for k, v in empty.items() if v})
    if dry:
        print("[dry run] nothing written")
        return 0
    out = DATASET / "data.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
