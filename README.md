# geospecimens-dataset-registry

A registry of versioned reference datasets published by geospecimens.org.
Each dataset is a folder with three things — metadata, a data table, and a data
dictionary — packaged as a [Frictionless Data Package](https://datapackage.org).
Versions are dates.

The registry also holds the reference datasets of the Swiss Geological Collections
Portal: `ch-portal-dataset-registry` was merged into it on 2026-12-11, its datasets
transformed to this registry's layout and rules.

| Dataset | What it is |
|---|---|
| `datasets/dana-classification` | New Dana classification, 8th ed. — a hierarchy (classification structure) |
| `datasets/strunz-classification` | Nickel-Strunz classification, 10th ed. (MinDat) — a hierarchy (classification structure) |
| `datasets/gk500` | Geological Map of Switzerland 1:500 000 (swisstopo) with lithological attributes — one row per map polygon, German values |
| `datasets/tk500` | Tectonic Map of Switzerland 1:500 000, 4th ed. 2024 (swisstopo) — one row per map polygon, domain > subdomain > unit > subunit |
| `datasets/meteorite-classifications` | Meteorite classification, Weisberg et al. (2006) extended with the Meteoritical Bulletin, with Wikidata mappings — a hierarchy (classification structure) |
| `datasets/mineral-names` | Mineral species, varieties, groups and series with en/de/fr labels — a flat table |
| `datasets/rock-classifications` | Rock names from the BGS, Mindat, IUGS metamorphic and USGS volcanic schemes with de/fr/it labels — a flat table |
| `datasets/geologic-timescales` | Intervals of 119 international, regional, bio-, magnetostratigraphic and planetary timescales with en/de/fr/it labels, ages and per-timescale citation and license — one row per interval per timescale |
| `datasets/geopolitical` | ISO 3166-1 countries, first-order divisions (states, provinces…) and US second-order divisions (counties…) in one table linked by `parent_id` |
| `datasets/world-countries` | The 249 ISO 3166-1 countries and territories with their codes and short names in 37 languages (world_countries, MIT) — a flat table, one column per language |
| `datasets/gadm` | GADM 4.1 administrative units, levels 0–3 (countries, states/cantons, districts, municipalities) in one table linked by `parent_id` — attribute table only; `data.csv` is DVC-tracked, not in git (GADM license) |
| `datasets/metsocbulletin` | The Meteoritical Bulletin Database, every entry with its header and write-up fields — a flat table; `data.csv` is DVC-tracked, not in git (no redistribution license stated) |
| `datasets/geospecimens-vocabularies` | The concepts of the seven GeoSpecimens SKOS vocabularies (material category, name type, hazard type, part proportion, aggregate form, luster, assertion types) — a flat table, filter on `vocabulary` |

The live catalog of every dataset and version is `registry.json` / `registry.csv`
(and `docs/index.md`, published to GitHub Pages). They are generated — never edit them.

## The versioning rule

1. **Every dataset has a data dictionary.** `validate.py` refuses a dataset without `dictionary.csv`.
2. **Any change to `datapackage.json`, `data.csv` or `dictionary.csv` is a new version**, and
   versions are dates (`YYYY-MM-DD`, or `YYYY-MM-DD.1` for a second release the same day).
3. A version is published when the commit reaches `main`: CI tags it
   `<dataset-id>/<version>`, creates a GitHub Release with the files attached, and
   rebuilds the catalog. A changed dataset without a later version **fails CI**
   (`src/validate/check_versions.py`), so an unversioned change cannot land.

You normally never type a version: the pre-commit hook stamps today's date (and
the file hashes) into `datapackage.json` whenever you commit a change to those
files, and adds a changelog stub for you to fill in.

The working tree holds only the **current** version of each dataset; every
published version is a tag and a release, and the sha256 of each file is recorded
in that version's `datapackage.json`, so a cited version can always be verified.

## Layout of a dataset

```
datasets/<dataset-id>/
  datapackage.json   metadata: title, description, version, created, modified,
                     licenses, contributors, sources, citation, file hashes
  data.csv           the data table (UTF-8, comma-separated, header row)
  dictionary.csv     the data dictionary — one row per column of data.csv (you edit this)
  schema.json        Table Schema generated from dictionary.csv (do not edit)
  CHANGELOG.md       one entry per version, newest first
  provenance/        optional: the export report and source data dictionary the data came
                     from (kept for the record; not part of a release, not versioned)
  sources/           optional: the source export(s) data.csv was built from
  metadata/dcat.csv  DCAT 3 metadata record generated from datapackage.json by
                     src/build/build_dcat_metadata.py (do not edit)
```

`datasets/dist/` is not a dataset: it is the staging folder where `src/load/build_dist.py`
writes distribution bundles for all datasets. It is gitignored and skipped by `validate.py`
and the other scripts, and holds no licensing of its own — each bundle carries its dataset's
license record.

The dictionary columns are defined in `schemas/dictionary.schema.json`. The first
eleven are the ones you'll use most:

| column | meaning |
|---|---|
| `field` | column name exactly as in `data.csv` |
| `title`, `description` | label and definition |
| `type` | `string`, `integer`, `number`, `boolean`, `date`, `datetime`, … |
| `format` | e.g. `uri`, `email`, or a date pattern |
| `constraints_required`, `constraints_unique` | `true` / blank |
| `constraints_enum` | allowed values, separated by `\|` |
| `constraints_minimum`, `constraints_maximum` | bounds |
| `example` | an example value |

Optional columns: `references` (foreign key, e.g. `self.id` for a parent → id self
join), `xsd_datatype`, and the semantic mapping set `qualified_term`,
`qualified_term_iri`, `qualified_term_standard`, `mapping_match`, `mapping_note`.

## Setup (once)

```bash
git clone https://github.com/geospecimens/geospecimens-dataset-registry
cd geospecimens-dataset-registry
python -m venv .venv && . .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
git config core.hooksPath src/hooks          # auto-version on commit
python src/validate/validate.py                       # everything should say OK
```

## Add a new dataset

Step-by-step version: [docs/how-to/add-a-dataset.md](docs/how-to/add-a-dataset.md).

```bash
python src/build/new_dataset.py my-dataset --title "My Dataset" --description "What it is"
```

1. Put your table in `datasets/my-dataset/data.csv`.
2. Describe every column in `datasets/my-dataset/dictionary.csv` (one row per column).
3. Fill in `datapackage.json`: description, keywords, licenses, contributors, sources, citation.
4. Build and check:

```bash
python src/build/build_schema.py datasets/my-dataset
python src/validate/validate.py datasets/my-dataset
```

`validate.py` checks that every column in `data.csv` is in the dictionary and vice
versa, that values match their declared types and constraints, that the changelog
mentions the current version, and that `schema.json` is up to date.

For a classification system, don't hand-build `data.csv` — see
[Classification datasets](#classification-datasets) below.

## Publish a version (release)

Commit and push the change to `main` (directly or via a pull request). That's it:

```bash
git add datasets/my-dataset
git commit -m "my-dataset: add 2026 species"   # hook stamps version 2026-12-11 + hashes, adds a CHANGELOG stub
# edit datasets/my-dataset/CHANGELOG.md to describe the change, then amend or commit again
git push
```

On `main`, CI tags `my-dataset/2026-12-11`, publishes the release (`data.csv`,
`dictionary.csv`, `schema.json`, `datapackage.json`, zip) and regenerates
`registry.json`, `registry.csv` and `docs/index.md`.

`src/load/release.sh my-dataset [YYYY-MM-DD]` does the same steps explicitly
(build schema → stamp → validate → check → commit → push) if you'd rather not
rely on the hook, or want a specific date.

To see what the next push would release: `python src/validate/check_versions.py`.

## Build a distribution bundle

To hand a dataset to someone as plain CSV files rather than a data package:

```bash
python src/load/build_dist.py                      # every dataset
python src/load/build_dist.py datasets/my-dataset  # one dataset; --clean empties datasets/dist/ first
```

This reads `datapackage.json` and writes to the shared staging folder `datasets/dist/`
the data table as `my-dataset.csv`, the dictionary as `my-dataset-dictionary.csv`,
and `my-dataset-<version>.zip`. The zip holds the two CSVs plus, under `my-dataset/`,
a copy of the source data package (`datapackage.json`, `data.csv`, `dictionary.csv`,
`schema.json`, `CHANGELOG.md`, the license text files and `metadata/`); raw exports in
`sources/` and `provenance/` are not bundled. The CSVs are rewritten UTF-8/LF with a
header row; if a dataset has no `dictionary.csv` the dictionary is derived from
`schema.json`. `datasets/dist/` is gitignored build output; the published artifact
remains the GitHub Release.

## Update a dataset

Edit `data.csv` / `dictionary.csv` / `datapackage.json`, commit (the hook bumps
the version), describe the change in `CHANGELOG.md`, push. Nothing is a new
version until it is on `main` and tagged; nothing changed can reach `main`
without a new version.

## Get a specific version

- Browse: `https://github.com/<owner>/<repo>/tree/<dataset-id>/<date>/datasets/<dataset-id>`
- Download: the GitHub Release for tag `<dataset-id>/<date>`, or
  `.../releases/download/<dataset-id>/<date>/data.csv`
- Locally: `git show <dataset-id>/<date>:datasets/<dataset-id>/data.csv > data.csv`
- Verify: compare `sha256sum data.csv` with `resources[].hash` in that version's `datapackage.json`.
- Programmatically: read `registry.json` — every dataset, every version, every file URL and hash.

Citing: use the `citation` field in `datapackage.json`, which includes the version date.

## Classification datasets

All classification systems (Dana, Strunz, and any added later — Hey's, IMA groups…)
share one structure, so they can be queried the same way and joined to each other.
`data.csv` starts with the same base columns, in this order:

| column | meaning |
|---|---|
| `id` | stable row key (primary key) |
| `code` | the number in the scheme (`01.01.01.01`, `9.DE.25`). **Not** necessarily unique: species often share their group's code |
| `rank` | `class`, `subclass`, `division`, `family`, `group`, `species`, … |
| `label` | name of the node (may be empty for unnamed groups) |
| `parent_id` | `id` of the parent row — the recursive self join (empty for roots) |
| `parent_code` | the parent's `code`, for convenience |
| `depth` | 0 for roots |
| `path` | ids from root to node, `/`-separated — a prefix match selects a subtree with no recursion |
| `mineral_name_uri` | link to `mineral-names.data.name_uri`, when known |

Scheme-specific columns follow (Dana: `class`, `subclass`, `group`, `species`,
`ideal_formula`; Strunz: `class`, `division`, `family`, `group`, `mindat_uri`) and
are documented in each dataset's dictionary as extensions. The dictionary declares
`parent_id` with `references = self.id`, so validation fails if any parent is missing.

To add a classification system, export it with columns `<scheme>_number, rank,
label, parent_number, …extras` and run:

```bash
python src/transform/prepare_classification.py export.csv datasets/heys-classification/data.csv \
    --code-column heys_number --scheme heys            # add --id-column if the source has stable ids
```

Then copy the nine base rows of `datasets/dana-classification/dictionary.csv` into
the new dictionary, add rows for the extra columns, and continue as for any dataset.

Walking the tree, e.g. in SQLite/DuckDB/Postgres:

```sql
-- ancestors of a node
WITH RECURSIVE up AS (
  SELECT * FROM data WHERE id = :id
  UNION ALL
  SELECT d.* FROM data d JOIN up ON d.id = up.parent_id
) SELECT * FROM up;

-- or the whole subtree without recursion
SELECT * FROM data WHERE path LIKE (SELECT path FROM data WHERE id = :id) || '/%';
```

`mineral-names` is **not** a hierarchy: it's one row per name record, with the
columns and dictionary carried over verbatim from the registry export.
`rock-classifications` is not one either, despite its name: it's one row per entry,
with the entries of four schemes (BGS, Mindat, IUGS metamorphic, USGS volcanic) side by
side — filter on `classification_system` to work with one scheme.

## Scripts

Scripts live under `src/`, one folder per kind of step, following the standard pipeline
repository scaffolding (`pipeline-repo-scaffolding`). Only the folders this registry
needs exist. `src/hooks/` is the one folder outside that scheme: git needs a directory
that holds nothing but hooks. Run every script from the repository root.

| folder | purpose |
|---|---|
| `src/build/` | builders that assemble supporting artifacts: a dataset's `schema.json`, the catalog, DCAT metadata records, the DCAT schema, a new dataset's skeleton |
| `src/transform/` | steps that reshape a source export into a dataset's `data.csv` without changing what it means |
| `src/validate/` | checks that pass or fail: dataset validation and the versioning rule |
| `src/load/` | release steps that stamp, bundle and push a version; they move data, they do not change it |
| `src/hooks/` | git hooks; enable with `git config core.hooksPath src/hooks` |

| script | does |
|---|---|
| `src/build/new_dataset.py` | scaffold a dataset folder |
| `src/build/build_schema.py` | `dictionary.csv` → `schema.json` (and inlines the dictionary schema into `datapackage.json`) |
| `src/build/build_registry.py` | regenerate `registry.json`, `registry.csv`, `docs/index.md` from tags |
| `src/build/build_dcat_metadata.py` | `datapackage.json` → `datasets/<id>/metadata/dcat.csv`, a DCAT 3 record (one row per statement) |
| `src/build/build_dataset_metadata_schema.py` | regenerate the Swiss portal DCAT 3 dataset metadata schema in `schemas/dcat/` |
| `src/transform/prepare_classification.py` | normalize a classification export into the shared structure |
| `src/transform/prepare_geologic_timescales.py` | `datasets/geologic-timescales/sources/*.csv` → `data.csv` (adds `id`, normalises rank case) |
| `src/transform/prepare_geopolitical.py` | the three `datasets/geopolitical/sources/*.csv` exports → one `data.csv` linked by `parent_id` |
| `src/transform/prepare_gadm.py` | the four `datasets/gadm/sources/gadm410_adm*.csv` level exports → one `data.csv` linked by `parent_id` (`--dry-run` for counts) |
| `src/transform/prepare_world_countries.py` | `datasets/world-countries/sources/world.csv` → `data.csv` (renames the code columns, upper-cases the codes) |
| `src/transform/prepare_geospecimens_vocabularies.py` | the per-scheme `datasets/geospecimens-vocabularies/sources/*.csv` exports → one `data.csv` with a `vocabulary` column |
| `src/validate/validate.py` | all checks; `--strict` also requires hashes to be current |
| `src/validate/check_versions.py` | the rule: changed datasets must have a later version than their last tag |
| `src/load/stamp.py` | set version/modified and file hashes; `--bump` picks today's date; `--check` verifies |
| `src/load/build_dist.py` | rebuild a package as two CSVs (data + dictionary) in `datasets/dist/` and zip them with a copy of the package for distribution |
| `src/load/release.sh` | build schema → stamp → validate → check → commit → push |
| `src/hooks/pre-commit` | stamps today's version + hashes on any committed dataset change |

Documentation follows the same scaffolding: `docs/` is organised by Diátaxis
(`tutorials/`, `how-to/`, `reference/`, `explanation/`) plus `specifications/`,
`mappings/`, `reviews/` and `archive/`; see [docs/README.md](docs/README.md).
The current dataset inventory is [docs/reference/dataset_inventory.md](docs/reference/dataset_inventory.md).

## Swiss portal dataset metadata schema (DCAT 3)

`schemas/dcat/` holds the metadata schema for describing *collection* datasets
(specimen and occurrence data held by Swiss institutions) in the Swiss Geological
Collections Portal, modelled on W3C DCAT 3. It came over with `ch-portal-dataset-registry`
and is kept as a reference schema; it does not apply to the datasets in `datasets/`,
which are described by their `datapackage.json`. See [schemas/dcat/README.md](schemas/dcat/README.md).

## Licensing

Licensing is specified at two levels, and the more specific one wins:

- **Dataset level.** Each dataset's license is given by the `licenses` entry in its
  `datapackage.json` and by the license record kept in the dataset folder (the plain-text
  license or terms-of-use file, e.g. `CC-BY-4.0.txt` or `swisstopo-OGD-terms-of-use.txt`;
  canonical copies live in `licenses/`). This license applies to the compilation and to
  every record that carries no license of its own.
- **Record level.** Many datasets also carry licensing information per record, in a column
  such as `license` (for example `geologic-timescales`, where each timescale has its own
  license, or none). **Where a record states a license, that license takes precedence over
  the dataset-level license for that record.** Reusers must check the record-level column
  before redistributing a subset, and must respect any non-commercial or share-alike terms it
  states, as well as any source-attribution requirement in the dataset's terms of use.

The same statement is written into each generated `metadata/dcat.csv` as `dct:rights`.

## Conventions

- Dataset ids: lowercase kebab-case, equal to the folder name and `datapackage.json.name`.
- Versions: `YYYY-MM-DD` (UTC), optional `.n` for a same-day re-release.
- Files: UTF-8, LF line endings, comma-separated, header row.
- Large tables (tens of MB+) and tables whose license forbids redistribution (`gadm`, `metsocbulletin`): track
  `data.csv` with DVC (`dvc add datasets/<id>/data.csv`; the pointer and the folder's `.gitignore` are committed, the
  file is not). `validate.py` skips such a dataset where the file is not checked out; a release of it carries the
  metadata, dictionary and schema only. Git LFS is the alternative for a large table that may be published.
- DOIs: enable the Zenodo–GitHub integration on this repo; every release then gets a versioned DOI.
- License: [CC-BY-4.0](LICENSE) for the repository; new datasets default to it too (`new_dataset.py --license` to choose another).
