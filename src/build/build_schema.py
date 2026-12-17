#!/usr/bin/env python3
"""Generate schema.json (Frictionless Table Schema) from a dataset's dictionary.csv.

Usage:
    python src/build/build_schema.py datasets/<dataset-id>
    python src/build/build_schema.py --all

The dictionary is the human-edited source of truth; schema.json is derived and
should not be edited by hand. The dictionary's own columns are defined in
schemas/dictionary.schema.json.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASETS = REPO / "datasets"

NUMERIC_TYPES = {"number", "integer"}
MAPPING_COLUMNS = {
    "term": "qualified_term",
    "iri": "qualified_term_iri",
    "standard": "qualified_term_standard",
    "match": "mapping_match",
    "note": "mapping_note",
}
TEMPORAL_TYPES = {"date", "datetime", "time", "year", "yearmonth"}


def _bool(v: str | None) -> bool:
    return (v or "").strip().lower() in {"true", "1", "yes", "y"}


def _coerce(v: str, ftype: str):
    v = v.strip()
    if ftype == "integer":
        return int(v)
    if ftype == "number":
        return float(v)
    return v


def dictionary_to_schema(dictionary_path: Path) -> dict:
    fields = []
    foreign_keys: list[tuple[str, str]] = []
    with dictionary_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            name = (row.get("field") or "").strip()
            if not name:
                continue
            ftype = (row.get("type") or "string").strip() or "string"
            field: dict = {"name": name, "type": ftype}
            if row.get("title", "").strip():
                field["title"] = row["title"].strip()
            if row.get("description", "").strip():
                field["description"] = row["description"].strip()
            if row.get("format", "").strip():
                field["format"] = row["format"].strip()
            if row.get("example", "").strip():
                field["example"] = row["example"].strip()
            # Optional semantic-mapping columns (kept as custom field properties).
            mapping = {k: row[c].strip() for k, c in MAPPING_COLUMNS.items() if row.get(c, "").strip()}
            if mapping:
                field["mapping"] = mapping
            if row.get("xsd_datatype", "").strip():
                field["xsdType"] = row["xsd_datatype"].strip()
            ref = (row.get("references") or "").strip()
            if ref:
                foreign_keys.append((name, ref))

            constraints: dict = {}
            if _bool(row.get("constraints_required")):
                constraints["required"] = True
            if _bool(row.get("constraints_unique")):
                constraints["unique"] = True
            enum = (row.get("constraints_enum") or "").strip()
            if enum:
                constraints["enum"] = [e.strip() for e in enum.split("|") if e.strip()]
            for key in ("minimum", "maximum"):
                raw = (row.get(f"constraints_{key}") or "").strip()
                if raw:
                    constraints[key] = _coerce(raw, ftype) if ftype in NUMERIC_TYPES else raw
            if constraints:
                field["constraints"] = constraints
            fields.append(field)

    schema: dict = {
        "$schema": "https://datapackage.org/profiles/2.0/tableschema.json",
        "fields": fields,
    }
    # Convention: a unique+required field named "id" (or the first unique field) is the primary key.
    unique_fields = [f["name"] for f in fields if f.get("constraints", {}).get("unique")]
    if "id" in unique_fields:
        schema["primaryKey"] = ["id"]
    elif unique_fields:
        schema["primaryKey"] = [unique_fields[0]]
    # references column: "<resource>.<field>"; resource "self" (or "data") is a self join.
    fks = []
    for field_name, ref in foreign_keys:
        resource, _, target = ref.rpartition(".")
        if resource in ("self", "data", ""):
            resource = ""
        fks.append({"fields": [field_name], "reference": {"resource": resource, "fields": [target]}})
    if fks:
        schema["foreignKeys"] = fks
    return schema


DICTIONARY_SCHEMA = REPO / "schemas" / "dictionary.schema.json"


def build(dataset_dir: Path) -> Path:
    dictionary = dataset_dir / "dictionary.csv"
    if not dictionary.exists():
        raise FileNotFoundError(f"{dictionary} not found")
    schema = dictionary_to_schema(dictionary)
    out = dataset_dir / "schema.json"
    out.write_text(json.dumps(schema, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # The dictionary resource uses the registry-wide dictionary schema. Frictionless
    # refuses "../" paths, so the shared schema is inlined into datapackage.json.
    dp = dataset_dir / "datapackage.json"
    if dp.exists():
        pkg = json.loads(dp.read_text(encoding="utf-8"))
        shared = json.loads(DICTIONARY_SCHEMA.read_text(encoding="utf-8"))
        for res in pkg.get("resources", []):
            if res.get("name") == "dictionary":
                res["schema"] = shared
        dp.write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset", nargs="?", help="Path to a dataset directory (datasets/<id>)")
    ap.add_argument("--all", action="store_true", help="Build schema.json for every dataset")
    args = ap.parse_args(argv)

    if args.all:
        targets = sorted(p for p in DATASETS.iterdir() if (p / "datapackage.json").exists())
    elif args.dataset:
        targets = [Path(args.dataset).resolve()]
    else:
        ap.error("give a dataset directory or --all")

    for d in targets:
        out = build(d)
        print(f"wrote {out.relative_to(REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
