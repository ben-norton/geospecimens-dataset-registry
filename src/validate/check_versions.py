#!/usr/bin/env python3
"""Enforce the versioning rule:

    A dataset's version is a date. Any change to datapackage.json, data.csv or
    dictionary.csv since the dataset's last release requires a new, later version.

For every dataset this compares the working tree against the latest release tag
(<dataset-id>/<version>) and reports one of:

    unchanged   files identical to the last release
    new         never released; version in datapackage.json will be the first tag
    bump        files changed and version is later than the last release  -> ready to release
    STALE       files changed but version is not later than the last release -> error

Usage:
    python src/validate/check_versions.py            # human report; exit 1 on any STALE
    python src/validate/check_versions.py --json     # {"release": [...ids needing a tag...], "stale": [...]}
    python src/validate/check_versions.py --changed  # just the ids that differ from their last tag
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASETS = REPO / "datasets"
VERSIONED_FILES = ["datapackage.json", "data.csv", "dictionary.csv"]


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True)


def version_key(v: str) -> tuple:
    date, _, n = v.partition(".")
    return (date, int(n) if n.isdigit() else 0)


def latest_tag_version(dataset_id: str) -> str | None:
    out = git("tag", "--list", f"{dataset_id}/*").stdout.split()
    versions = [t.split("/", 1)[1] for t in out]
    return max(versions, key=version_key) if versions else None


def changed_since(dataset_id: str, version: str) -> bool:
    paths = [f"datasets/{dataset_id}/{f}" for f in VERSIONED_FILES]
    r = git("diff", "--quiet", f"{dataset_id}/{version}", "--", *paths)
    return r.returncode != 0


def report() -> list[dict]:
    rows = []
    for d in sorted(p for p in DATASETS.iterdir() if (p / "datapackage.json").exists()):
        pkg = json.loads((d / "datapackage.json").read_text(encoding="utf-8"))
        current = str(pkg.get("version", ""))
        last = latest_tag_version(d.name)
        if last is None:
            status = "new"
        elif not changed_since(d.name, last):
            status = "unchanged"
        elif version_key(current) > version_key(last):
            status = "bump"
        else:
            status = "STALE"
        rows.append({"id": d.name, "version": current, "last_release": last, "status": status})
    return rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--changed", action="store_true")
    args = ap.parse_args(argv)
    rows = report()
    stale = [r["id"] for r in rows if r["status"] == "STALE"]
    release = [r["id"] for r in rows if r["status"] in ("new", "bump")]

    if args.json:
        print(json.dumps({"release": release, "stale": stale, "datasets": rows}))
    elif args.changed:
        print("\n".join(r["id"] for r in rows if r["status"] != "unchanged"))
    else:
        for r in rows:
            print(f"[{r['status']:<9}] {r['id']:<30} version {r['version']:<14} last release {r['last_release'] or '—'}")
        if stale:
            print(f"\n{len(stale)} dataset(s) changed without a new version. Run: python src/load/stamp.py datasets/<id>"
                  f" and add a CHANGELOG entry.", file=sys.stderr)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
