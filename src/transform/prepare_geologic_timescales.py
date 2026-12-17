#!/usr/bin/env python3
"""Build datasets/geologic-timescales/data.csv from the GeoSpecimens registry export.

Usage:
    python src/transform/prepare_geologic_timescales.py [sources/<export>.csv]

Default input: the newest geologic_timescale_intervals_*.csv in
datasets/geologic-timescales/sources/.

Transformations (all recorded in CHANGELOG.md):
  * prepend an integer `id` (1..N, source order): the export's `uuid` identifies
    the interval, and the same interval appears in several timescales, so the
    row key is (uuid, title) and a single-column key is added for the package.
  * normalise case variants of interval_rank: subage -> Subage,
    subepoch / Sub-Epoch -> Subepoch. Nothing else is renamed.
  * strip surrounding whitespace from every value.
  * write UTF-8, LF, header row (the export is already UTF-8 without BOM).
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASET = REPO / "datasets" / "geologic-timescales"

RANK_FIX = {"subage": "Subage", "subepoch": "Subepoch", "Sub-Epoch": "Subepoch"}


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv:
        src = Path(argv[0])
    else:
        candidates = sorted((DATASET / "sources").glob("geologic_timescale_intervals_*.csv"))
        if not candidates:
            raise SystemExit("no geologic_timescale_intervals_*.csv in sources/")
        src = candidates[-1]

    with src.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        columns = ["id"] + list(reader.fieldnames)
        out_rows = []
        fixed_ranks = 0
        for i, row in enumerate(reader, start=1):
            row = {k: (v or "").strip() for k, v in row.items()}
            if row["interval_rank"] in RANK_FIX:
                row["interval_rank"] = RANK_FIX[row["interval_rank"]]
                fixed_ranks += 1
            row["id"] = str(i)
            out_rows.append(row)

    out = DATASET / "data.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(out_rows)
    print(f"wrote {out.relative_to(REPO)}: {len(out_rows)} rows, {len(columns)} columns "
          f"(from {src.name}; {fixed_ranks} interval_rank values normalised)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
