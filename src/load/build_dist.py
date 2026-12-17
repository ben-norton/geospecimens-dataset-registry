#!/usr/bin/env python3
"""Reconstruct a data package as a pair of CSV files and zip them for distribution.

Usage:
    python src/load/build_dist.py                              # every dataset under datasets/
    python src/load/build_dist.py datasets/<dataset-id> [...]  # just these
    python src/load/build_dist.py --clean                      # empty datasets/dist/ first

For each dataset the script reads datapackage.json, resolves its two tabular
resources (the data table and the data dictionary) and writes, into the shared
staging folder datasets/dist/:

    datasets/dist/<dataset-id>.csv                 the data table
    datasets/dist/<dataset-id>-dictionary.csv      the data dictionary (one row per column)
    datasets/dist/<dataset-id>-<version>.zip       the bundle, ready to distribute

The zip holds the two CSVs at its root plus, under <dataset-id>/, a copy of the
source data package: datapackage.json, data.csv, dictionary.csv, schema.json,
CHANGELOG.md, the license / terms-of-use text files and metadata/. Raw exports
(sources/, provenance/) are not bundled.

The CSVs are rebuilt through the csv module, so they come out UTF-8 without BOM,
LF line endings, comma-separated, header row first, whatever the source looked
like. If a dataset has no dictionary.csv the dictionary is derived from the
fields of schema.json so a distribution always carries one.

Zip entries are stamped with the package's "modified" time, so building the same
version twice yields byte-identical archives. datasets/dist/ is an intermediary
for distribution: gitignored, skipped by validate.py and the other scripts, and
holding no licensing of its own (the license record travels inside each bundle).
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATASETS = ROOT / "datasets"

# dictionary.csv columns, in the order the dictionary schema defines them
DICTIONARY_COLUMNS = [
    "field", "title", "description", "type", "format",
    "constraints_required", "constraints_unique", "constraints_enum",
    "constraints_minimum", "constraints_maximum", "example", "references",
    "xsd_datatype", "qualified_term", "qualified_term_iri",
    "qualified_term_standard", "mapping_match", "mapping_note",
]


def load_package(dataset_dir: Path) -> dict:
    dp = dataset_dir / "datapackage.json"
    if not dp.exists():
        raise FileNotFoundError(f"{dataset_dir}: no datapackage.json")
    return json.loads(dp.read_text(encoding="utf-8"))


def local_path(dataset_dir: Path, res: dict) -> Path | None:
    p = res.get("path")
    if isinstance(p, list):
        p = p[0] if p else None
    if isinstance(p, str) and not p.startswith(("http://", "https://")):
        return dataset_dir / p
    return None


def find_resources(dataset_dir: Path, pkg: dict) -> tuple[Path, Path | None]:
    """Return (data path, dictionary path or None), from the package's resources
    with the conventional file names as fallback."""
    data = dictionary = None
    for res in pkg.get("resources", []):
        path = local_path(dataset_dir, res)
        if path is None:
            continue
        if res.get("name") == "dictionary":
            dictionary = path
        elif data is None:
            data = path
    data = data or dataset_dir / "data.csv"
    if dictionary is None:
        dictionary = dataset_dir / "dictionary.csv"
    if not dictionary.exists():
        dictionary = None  # caller derives one from the schema
    if not data.exists():
        raise FileNotFoundError(f"{dataset_dir}: data table {data.name} missing")
    return data, dictionary


def read_csv(path: Path) -> list[list[str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as fh:
        return list(csv.reader(fh))


def write_csv(path: Path, rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerows(rows)


def dictionary_from_schema(dataset_dir: Path, pkg: dict) -> list[list[str]]:
    """Derive dictionary rows from schema.json (or an inlined schema) when a
    dataset ships no dictionary.csv."""
    schema = None
    for res in pkg.get("resources", []):
        if res.get("name") != "dictionary" and "schema" in res:
            schema = res["schema"]
            break
    if isinstance(schema, str):
        schema = json.loads((dataset_dir / schema).read_text(encoding="utf-8"))
    if not isinstance(schema, dict):
        raise FileNotFoundError(f"{dataset_dir}: no dictionary.csv and no schema to derive one from")

    rows = [DICTIONARY_COLUMNS]
    for f in schema.get("fields", []):
        c = f.get("constraints", {})
        enum = c.get("enum")
        row = {
            "field": f.get("name", ""),
            "title": f.get("title", ""),
            "description": f.get("description", ""),
            "type": f.get("type", "string"),
            "format": f.get("format", "") if f.get("format") != "default" else "",
            "constraints_required": "true" if c.get("required") else "",
            "constraints_unique": "true" if c.get("unique") else "",
            "constraints_enum": "|".join(map(str, enum)) if enum else "",
            "constraints_minimum": str(c.get("minimum", "")),
            "constraints_maximum": str(c.get("maximum", "")),
            "example": str(f.get("example", "")),
            "references": f.get("references", ""),
            "xsd_datatype": f.get("xsd_datatype", ""),
        }
        rows.append([row.get(col, "") for col in DICTIONARY_COLUMNS])
    return rows


def zip_timestamp(pkg: dict) -> tuple[int, int, int, int, int, int]:
    """A fixed, package-derived timestamp so rebuilds are reproducible."""
    stamp = pkg.get("modified") or pkg.get("created")
    try:
        t = dt.datetime.fromisoformat(str(stamp).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        t = dt.datetime(1980, 1, 1)
    t = max(t.replace(tzinfo=None), dt.datetime(1980, 1, 1))  # zip epoch
    return (t.year, t.month, t.day, t.hour, t.minute, t.second)


def package_files(dataset_dir: Path) -> list[Path]:
    """The files of the source data package to bundle: everything in the dataset
    folder except build output (dist/) and raw source exports (sources/, provenance/)."""
    skip_dirs = {"dist", "sources", "provenance", "__pycache__"}
    files = []
    for p in sorted(dataset_dir.rglob("*")):
        if p.is_dir():
            continue
        if any(part in skip_dirs for part in p.relative_to(dataset_dir).parts[:-1]):
            continue
        files.append(p)
    return files


def build(dataset_dir: Path, dist: Path) -> Path:
    pkg = load_package(dataset_dir)
    dataset_id = pkg.get("name") or dataset_dir.name
    version = str(pkg.get("version") or "unversioned")
    data_src, dict_src = find_resources(dataset_dir, pkg)
    dist.mkdir(exist_ok=True)

    data_out = dist / f"{dataset_id}.csv"
    dict_out = dist / f"{dataset_id}-dictionary.csv"
    zip_out = dist / f"{dataset_id}-{version}.zip"

    write_csv(data_out, read_csv(data_src))
    if dict_src is not None:
        write_csv(dict_out, read_csv(dict_src))
    else:
        write_csv(dict_out, dictionary_from_schema(dataset_dir, pkg))

    ts = zip_timestamp(pkg)

    def put(zf: zipfile.ZipFile, arcname: str, data: bytes) -> None:
        info = zipfile.ZipInfo(arcname, date_time=ts)
        info.compress_type = zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        zf.writestr(info, data)

    with zipfile.ZipFile(zip_out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for f in (data_out, dict_out):
            put(zf, f.name, f.read_bytes())
        # a copy of the source data package, under <dataset-id>/
        for f in package_files(dataset_dir):
            put(zf, f"{dataset_id}/{f.relative_to(dataset_dir).as_posix()}", f.read_bytes())
    return zip_out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("datasets", nargs="*", type=Path,
                    help="dataset folders (default: every folder under datasets/ with a datapackage.json)")
    ap.add_argument("--clean", action="store_true", help="remove existing files in datasets/dist/ before building")
    args = ap.parse_args(argv)

    if args.datasets:
        targets = [p if p.is_absolute() else ROOT / p for p in args.datasets]
    else:
        targets = sorted(d for d in DATASETS.iterdir() if (d / "datapackage.json").exists())
        skipped = sorted(d.name for d in DATASETS.iterdir() if d.is_dir() and d not in targets and d.name != "dist")
        for name in skipped:
            print(f"skip  datasets/{name}: no datapackage.json", file=sys.stderr)

    def show(p: Path) -> str:
        return str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)

    dist = DATASETS / "dist"
    if args.clean and dist.exists():
        for old in dist.iterdir():
            if old.is_file():
                old.unlink()

    failures = 0
    for d in targets:
        try:
            out = build(d, dist)
        except Exception as exc:  # report every dataset, fail at the end
            failures += 1
            print(f"FAIL  {show(d)}: {exc}", file=sys.stderr)
            continue
        print(f"built {show(out)}  ({out.stat().st_size:,} bytes)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
