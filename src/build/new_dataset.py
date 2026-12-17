#!/usr/bin/env python3
"""Scaffold a new dataset folder.

Usage:
    python src/build/new_dataset.py <dataset-id> --title "Human title" [--description "..."]

Creates datasets/<dataset-id>/ with datapackage.json, an empty data.csv,
a dictionary.csv with the header row, CHANGELOG.md, and schema.json.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))  # src/build/
from build_schema import build as build_schema  # noqa: E402

# Full license entries for the common choices; any other SPDX id gets a generic entry.
LICENSES = {
    "CC-BY-4.0": {"name": "CC-BY-4.0", "path": "https://creativecommons.org/licenses/by/4.0/",
                  "title": "Creative Commons Attribution 4.0"},
    "CC0-1.0": {"name": "CC0-1.0", "path": "https://creativecommons.org/publicdomain/zero/1.0/",
                "title": "Creative Commons Zero v1.0 Universal"},
}

DICT_HEADER = ("field,title,description,type,format,constraints_required,constraints_unique,constraints_enum,"
               "constraints_minimum,constraints_maximum,example,references,xsd_datatype,qualified_term,qualified_term_iri,"
               "qualified_term_standard,mapping_match,mapping_note\n")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset_id")
    ap.add_argument("--title", required=True)
    ap.add_argument("--description", default="TODO")
    ap.add_argument("--license", default="CC-BY-4.0", help="SPDX license id (default: CC-BY-4.0, the registry license)")
    args = ap.parse_args(argv)

    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", args.dataset_id):
        raise SystemExit("dataset id must be lowercase kebab-case, e.g. mineral-classification")
    d = REPO / "datasets" / args.dataset_id
    if d.exists():
        raise SystemExit(f"{d} already exists")
    d.mkdir(parents=True)

    today = dt.date.today().isoformat()
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    pkg = {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": args.dataset_id,
        "title": args.title,
        "description": args.description,
        "version": today,
        "created": now,
        "modified": now,
        "homepage": "https://github.com/geospecimens/geospecimens-dataset-registry",
        "keywords": [],
        "licenses": [LICENSES.get(args.license, {"name": args.license, "path": f"https://spdx.org/licenses/{args.license}.html",
                                                 "title": args.license})],
        "contributors": [{"title": "TODO", "roles": ["creator"]}],
        "sources": [],
        "citation": f"TODO ({today[:4]}). {args.title} (version {today}) [Data set]. geospecimens.org.",
        "resources": [
            {"name": "data", "path": "data.csv", "format": "csv", "mediatype": "text/csv", "encoding": "utf-8",
             "dialect": {"delimiter": ","}, "schema": "schema.json"},
            {"name": "dictionary", "path": "dictionary.csv", "format": "csv", "mediatype": "text/csv", "encoding": "utf-8",
             "description": "Data dictionary for data.csv; schema.json is generated from it.",
             "schema": {}},   # filled in by build_schema.py from schemas/dictionary.schema.json
        ],
    }
    (d / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (d / "data.csv").write_text("id\n", encoding="utf-8")
    (d / "dictionary.csv").write_text(DICT_HEADER + "id,Identifier,Stable identifier for the row.,integer,,true,true,,,,1,,,,,,,\n", encoding="utf-8")
    (d / "CHANGELOG.md").write_text(f"# Changelog — {args.dataset_id}\n\nVersions are dates (`YYYY-MM-DD`). Newest first.\n\n## {today}\n\n- Initial release.\n", encoding="utf-8")
    build_schema(d)
    print(f"created datasets/{args.dataset_id}/ — fill in data.csv, dictionary.csv and datapackage.json, then run:\n"
          f"  python src/build/build_schema.py datasets/{args.dataset_id}\n"
          f"  python src/validate/validate.py datasets/{args.dataset_id}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
