#!/usr/bin/env python3
"""Stamp a dataset for release: set version/modified, compute file hashes and sizes.

Usage:
    python src/load/stamp.py datasets/<dataset-id>                 # version = today (UTC)
    python src/load/stamp.py datasets/<dataset-id> --version 2026-12-11
    python src/load/stamp.py datasets/<dataset-id> --check         # verify hashes only, no writes

What it does to datapackage.json:
  * sets "version" to the date given (or today), and "modified" to now (UTC)
  * sets "created" if missing
  * for every resource with a local "path": sets "bytes" and "hash" (sha256:<hex>)

Hashes are what make a version verifiable: anyone citing
"<dataset-id> version 2026-12-11" can check the sha256 of data.csv against the
value in datapackage.json for that tag.

--check exits non-zero if any stored hash/bytes differ from the files on disk,
which is what CI uses to make sure a release wasn't made from stale metadata.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

VERSION_RE = re.compile(r"^\d{4}-\d{2}-\d{2}(\.\d+)?$")


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return "sha256:" + h.hexdigest()


def load(dataset_dir: Path) -> tuple[Path, dict]:
    dp = dataset_dir / "datapackage.json"
    return dp, json.loads(dp.read_text(encoding="utf-8"))


def resource_files(dataset_dir: Path, pkg: dict):
    for res in pkg.get("resources", []):
        p = res.get("path")
        if isinstance(p, str) and not p.startswith(("http://", "https://")):
            yield res, dataset_dir / p


def check(dataset_dir: Path) -> list[str]:
    _, pkg = load(dataset_dir)
    problems = []
    if not VERSION_RE.match(str(pkg.get("version", ""))):
        problems.append(f"version {pkg.get('version')!r} is not YYYY-MM-DD[.n]")
    for res, path in resource_files(dataset_dir, pkg):
        if not path.exists():
            problems.append(f"resource {res.get('name')}: {path.name} missing")
            continue
        if res.get("hash") != sha256_of(path):
            problems.append(f"resource {res.get('name')}: hash does not match {path.name}")
        if res.get("bytes") != path.stat().st_size:
            problems.append(f"resource {res.get('name')}: bytes does not match {path.name}")
    return problems


def stamp(dataset_dir: Path, version: str | None) -> dict:
    dp, pkg = load(dataset_dir)
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    version = version or now.date().isoformat()
    if not VERSION_RE.match(version):
        raise SystemExit(f"version {version!r} must be YYYY-MM-DD or YYYY-MM-DD.n")

    pkg["version"] = version
    pkg["modified"] = now.isoformat().replace("+00:00", "Z")
    pkg.setdefault("created", pkg["modified"])

    for res, path in resource_files(dataset_dir, pkg):
        if not path.exists():
            raise SystemExit(f"resource {res.get('name')}: {path} not found")
        res["bytes"] = path.stat().st_size
        res["hash"] = sha256_of(path)

    dp.write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return pkg


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", help="Path to a dataset directory (datasets/<id>)")
    ap.add_argument("--version", help="Version date YYYY-MM-DD (default: today, UTC)")
    ap.add_argument("--check", action="store_true", help="Verify stored hashes/bytes; write nothing")
    ap.add_argument("--bump", action="store_true",
                    help="Choose the version automatically: today, or today.n if today is already released; "
                         "keep the current version if it is already later than the last release")
    args = ap.parse_args(argv)
    d = Path(args.dataset).resolve()

    if args.check:
        problems = check(d)
        for p in problems:
            print(f"ERROR {d.name}: {p}", file=sys.stderr)
        print(f"{d.name}: {'ok' if not problems else f'{len(problems)} problem(s)'}")
        return 1 if problems else 0

    version = args.version
    if args.bump and not version:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validate"))
        from check_versions import latest_tag_version, version_key  # noqa: E402
        current = str(json.loads((d / "datapackage.json").read_text(encoding="utf-8")).get("version", ""))
        last = latest_tag_version(d.name)
        today = dt.datetime.now(dt.timezone.utc).date().isoformat()
        if last is None or version_key(current) > version_key(last):
            version = current if VERSION_RE.match(current) else today
        elif version_key(today) > version_key(last):
            version = today
        else:  # a release already happened today
            version = f"{today}.{version_key(last)[1] + 1}"
    pkg = stamp(d, version)
    print(f"{pkg['name']} stamped as version {pkg['version']}")
    for res in pkg["resources"]:
        if "hash" in res:
            print(f"  {res['path']}: {res['bytes']} bytes {res['hash']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
