# Dataset metadata schema for the Swiss portal (DCAT 3)

> **Status in this registry.** Carried over from `ch-portal-dataset-registry` when that
> repository was merged into this one (2026-12-11). It is a reference schema for describing
> collection datasets (specimen/occurrence data held by Swiss institutions) in the Swiss
> Geological Collections Portal. It does **not** govern the reference datasets in
> `datasets/`: those are described by their Frictionless `datapackage.json` and data
> dictionary, as set out in the main README. The generator now lives at
> `src/build/build_dataset_metadata_schema.py` and writes to this folder.


Metadata schema for datasets in the authoritative dataset registry of the Swiss geology collections portal.
Modelled on [W3C DCAT 3](https://www.w3.org/TR/vocab-dcat-3/) (Recommendation, 22 Aug 2024):
a `dcat:Dataset` with its `dcat:Distribution`s and a `dcat:CatalogRecord`, using the DCTERMS, PROV-O,
ADMS, SPDX, FOAF, vCard and LOCN properties DCAT 3 itself uses, plus a small `reg:` extension for
collections-specific fields (record count, IPT URL, sensitivity flag, GRSciColl keys, geologic age coverage).

| File | Purpose |
|---|---|
| `dataset_metadata_schema.csv` | Field dictionary — one row per field, nested fields included (`parent` column). Columns: DCAT property + IRI, RDF range, JSON type, cardinality, required/repeatable, controlled vocabulary, example, source spec. |
| `dataset_metadata_schema.json` | JSON Schema (draft 2020-12) for one registry record. Every property carries an `x-dcat` block (property, IRI, range, cardinality) so records export to DCAT RDF without loss. |
| `dataset_metadata_context.jsonld` | JSON-LD context: a record that validates against the JSON Schema can be read directly as DCAT RDF by adding `"@context"`. |

All three files are generated from one field list by `src/build/build_dataset_metadata_schema.py`; edit that script, not the outputs, and run `python src/build/build_dataset_metadata_schema.py` from the repository root.

## Conventions

- Field names are `snake_case`; repeating values are JSON arrays, nested entities are objects (`$defs`), consistent with the flat-table-plus-JSONB approach used elsewhere in the project.
- Multilingual literals (`title`, `description`, `rights`, `version_notes`) are language maps keyed by BCP 47 tag (`de`, `fr`, `it`, `rm`, `en`).
- Controlled values follow the EU authority tables used by DCAT-AP / opendata.swiss (data-theme, access-right, frequency, dataset-status, file-type), IANA media types, Creative Commons license IRIs and the ICS chronostratigraphic chart.
- `temporal_coverage` is the span of collecting events; `geologic_age_coverage` carries chronostratigraphic intervals. The two are deliberately separate.

## Required fields

`id`, `dataset_type`, `title`, `description`, `themes`, `publisher`, `contact_points`, `modified`, `status`,
`languages`, `license`, `access_rights`, `catalog_record`.

Cross-field rules (`allOf`): a dataset with status `COMPLETED` must have at least one distribution;
every dataset must carry at least one `qualified_relations` entry with `role = collection` pointing at a GRSciColl collection.

## Validating a record

```bash
pip install jsonschema
python -c "import json,jsonschema as j; s=json.load(open('schemas/dcat/dataset_metadata_schema.json')); \
j.Draft202012Validator(s, format_checker=j.FormatChecker()).validate(json.load(open('record.json')))"
```
