#!/usr/bin/env python3
"""Validate datasets: required files, metadata fields, version format, dictionary
vs. data header, hashes, and a full Frictionless validation of the package.

Usage:
    python src/validate/validate.py                     # all datasets
    python src/validate/validate.py datasets/<id>       # one dataset
    python src/validate/validate.py --strict            # also require hashes to be current

A dataset whose data.csv is tracked with DVC and not checked out (a data.csv.dvc beside a
missing data.csv: gadm, metsocbulletin) is skipped, not failed.

Exit code 1 on any error. Used by CI on every push and before every release.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASETS = REPO / "datasets"
SRC = REPO / "src"
sys.path[:0] = [str(SRC / "build"), str(SRC / "load")]

from build_schema import dictionary_to_schema  # noqa: E402
from stamp import VERSION_RE, check as check_hashes  # noqa: E402

REQUIRED_FILES = ["datapackage.json", "data.csv", "dictionary.csv", "schema.json", "CHANGELOG.md"]
REQUIRED_META = ["name", "title", "description", "version", "created", "modified", "licenses", "contributors", "resources"]
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SKIP = "skipped: "


def validate_dataset(d: Path, strict: bool) -> list[str]:
    errors: list[str] = []
    if not (d / "data.csv").exists() and (d / "data.csv.dvc").exists():
        # data tracked with DVC (license or size) and not pulled: nothing to validate the dictionary against
        return [SKIP + "data.csv is tracked with DVC and not checked out (dvc pull datasets/%s)" % d.name]
    for f in REQUIRED_FILES:
        if not (d / f).exists():
            errors.append(f"missing {f}")
    if errors:
        return errors

    pkg = json.loads((d / "datapackage.json").read_text(encoding="utf-8"))

    for k in REQUIRED_META:
        if k not in pkg or pkg[k] in ("", None, []):
            errors.append(f"datapackage.json: '{k}' is missing or empty")
    if pkg.get("name") != d.name:
        errors.append(f"datapackage.json: name {pkg.get('name')!r} must equal folder name {d.name!r}")
    if not NAME_RE.match(d.name):
        errors.append(f"folder name {d.name!r} must be lowercase kebab-case")
    if not VERSION_RE.match(str(pkg.get("version", ""))):
        errors.append(f"datapackage.json: version {pkg.get('version')!r} must be YYYY-MM-DD[.n]")

    # schema.json must be exactly what dictionary.csv generates
    try:
        expected = dictionary_to_schema(d / "dictionary.csv")
        actual = json.loads((d / "schema.json").read_text(encoding="utf-8"))
        if expected != actual:
            errors.append("schema.json is out of date — run src/build/build_schema.py")
    except Exception as e:  # noqa: BLE001
        errors.append(f"dictionary.csv could not be parsed: {e}")

    # dictionary resource must carry the current registry-wide dictionary schema
    shared = json.loads((REPO / "schemas" / "dictionary.schema.json").read_text(encoding="utf-8"))
    dict_res = next((r for r in pkg.get("resources", []) if r.get("name") == "dictionary"), None)
    if dict_res is None:
        errors.append("datapackage.json: no resource named 'dictionary'")
    elif dict_res.get("schema") != shared:
        errors.append("dictionary resource schema is out of date — run src/build/build_schema.py")

    # dictionary fields == data.csv header (order-insensitive)
    with (d / "dictionary.csv").open(newline="", encoding="utf-8") as fh:
        dict_fields = [r["field"].strip() for r in csv.DictReader(fh) if r.get("field", "").strip()]
    with (d / "data.csv").open(newline="", encoding="utf-8") as fh:
        header = next(csv.reader(fh), [])
    missing = sorted(set(header) - set(dict_fields))
    extra = sorted(set(dict_fields) - set(header))
    if missing:
        errors.append(f"data.csv columns not in dictionary: {missing}")
    if extra:
        errors.append(f"dictionary fields not in data.csv: {extra}")

    # CHANGELOG must mention the current version
    if f"## {pkg.get('version')}" not in (d / "CHANGELOG.md").read_text(encoding="utf-8"):
        errors.append(f"CHANGELOG.md has no '## {pkg.get('version')}' entry")

    if strict:
        errors += check_hashes(d)

    # Frictionless validation (schema + data types + constraints)
    r = subprocess.run(
        [sys.executable, "-m", "frictionless", "validate", "datapackage.json", "--json"],
        cwd=d, capture_output=True, text=True,
    )
    try:
        report = json.loads(r.stdout)
    except json.JSONDecodeError:
        errors.append(f"frictionless did not return a report: {r.stderr.strip()[:500]}")
        return errors
    if not report.get("valid", False):
        for task in report.get("tasks", []):
            for err in task.get("errors", []):
                errors.append(f"frictionless [{task.get('name')}] {err.get('message')}")
        for err in report.get("errors", []):
            errors.append(f"frictionless {err.get('message')}")
    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", nargs="?", help="datasets/<id> (default: all)")
    ap.add_argument("--strict", action="store_true", help="Require stored hashes/bytes to match files")
    args = ap.parse_args(argv)

    # datasets/dist is build output (src/load/build_dist.py), not a dataset
    targets = [Path(args.dataset).resolve()] if args.dataset else sorted(
        p for p in DATASETS.iterdir() if p.is_dir() and p.name != "dist")
    failed = skipped = 0
    for d in targets:
        errs = validate_dataset(d, args.strict)
        if errs and errs[0].startswith(SKIP):
            print(f"[SKIP] {d.name}: {errs[0][len(SKIP):]}")
            skipped += 1
            continue
        status = "OK " if not errs else "FAIL"
        print(f"[{status}] {d.name}")
        for e in errs:
            print(f"       - {e}")
        failed += bool(errs)
    note = f", {skipped} skipped (data not checked out)" if skipped else ""
    print(f"\n{len(targets) - failed - skipped}/{len(targets)} datasets valid{note}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
