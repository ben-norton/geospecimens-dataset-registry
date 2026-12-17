# How to add a new dataset to the registry

This walks through adding a dataset from an empty folder to its first published
version. It takes about fifteen minutes for a small table; most of that is
writing the data dictionary.

## Before you start

You need, once per clone:

```bash
git clone https://github.com/geospecimens/geospecimens-dataset-registry
cd geospecimens-dataset-registry
python -m venv .venv && . .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
git config core.hooksPath src/hooks          # enables automatic versioning on commit
```

And you need the dataset itself:

- **a table** — one CSV, UTF-8, comma-separated, one header row, one row per record;
- **a description of every column** — what it is, its type, whether it's required,
  allowed values if any;
- **the basics for citation** — title, a paragraph of description, who made it,
  where the data came from, and the license.

Choose a **dataset id**: lowercase, words separated by hyphens, stable forever.
It becomes the folder name, the `name` in the metadata, and the prefix of every
release tag. Examples: `dana-classification`, `mineral-names`, `rock-types-fr-de-it`.

## Step 1 — Scaffold the folder

```bash
python src/build/new_dataset.py rock-types --title "Rock Types" --description "One sentence on what it is"
```

This creates `datasets/rock-types/` with five files:

| file | what it is | who writes it |
|---|---|---|
| `datapackage.json` | metadata: title, description, version, dates, license, contributors, sources, citation, file hashes | you (hashes and dates are filled by scripts) |
| `data.csv` | the table | you |
| `dictionary.csv` | the data dictionary — one row per column of `data.csv` | you |
| `schema.json` | Table Schema generated from the dictionary | `build_schema.py` — never edit |
| `CHANGELOG.md` | one entry per version, newest first | you |

Every dataset must have all five. A dataset without a dictionary will not validate.

## Step 2 — Add the data

Replace `datasets/rock-types/data.csv` with your table. Requirements:

- UTF-8, comma-separated, LF line endings (git normalizes this), header row;
- column names: letters, digits and underscores, starting with a letter (`rock_name`, not `Rock Name`);
- empty cells mean "no value" — don't use `NULL`, `NA` or `-`;
- dates as ISO 8601 (`2026-12-11`), booleans as `true`/`false`;
- lists inside a cell separated by `|` (and say so in the dictionary).

If the dataset is a **classification system** (a hierarchy with parent–child
rows), don't hand-build the table — see [Classification datasets](#classification-datasets)
at the end.

## Step 3 — Write the data dictionary

Open `datasets/rock-types/dictionary.csv`. It has one row per column of
`data.csv`, in the same order. The scaffold gives you the header and an `id` row;
add the rest. The columns you'll use most:

| dictionary column | fill in |
|---|---|
| `field` | the column name, exactly as in the header |
| `title` | a short label — "Rock name" |
| `description` | what the value means, its units, how it was derived. Required. |
| `type` | `string`, `integer`, `number`, `boolean`, `date`, `datetime`, `year` |
| `format` | leave blank, or `uri` / `email` for strings, or a pattern for odd dates |
| `constraints_required` | `true` if every row must have a value |
| `constraints_unique` | `true` if values must not repeat — the first unique field becomes the primary key |
| `constraints_enum` | allowed values separated by `\|`, e.g. `igneous\|sedimentary\|metamorphic` |
| `constraints_minimum` / `constraints_maximum` | numeric or date bounds |
| `example` | a real value from the table |

Optional columns — leave blank if you don't need them:

| dictionary column | fill in |
|---|---|
| `references` | foreign key, `self.id` for a parent → id self join |
| `xsd_datatype` | `xsd:string`, `xsd:anyURI`, `xsd:integer`… for RDF output |
| `qualified_term`, `qualified_term_iri`, `qualified_term_standard` | the standard term this column maps to (`dwc:taxonRank`, its IRI, "Darwin Core") |
| `mapping_match` | `exact`, `close`, `analogous`, `approximate` or `none` |
| `mapping_note` | how to read the mapping, caveats |

A dictionary row for a typical column looks like this (blank optional columns omitted for readability):

```
field,title,description,type,format,constraints_required,constraints_unique,constraints_enum,...,example
rock_class,Rock class,Genetic class of the rock type.,string,,true,,igneous|sedimentary|metamorphic,...,igneous
```

Tip: in a spreadsheet editor, keep the header row frozen and save back as CSV.
Don't let the editor change the quoting or the encoding.

## Step 4 — Fill in the metadata

Open `datasets/rock-types/datapackage.json` and complete the fields marked
`TODO`, plus anything else you know:

| field | notes |
|---|---|
| `title`, `description` | the description is what people read in the catalog; a paragraph is fine |
| `keywords` | a few terms for discovery |
| `licenses` | SPDX id (`CC0-1.0`, `CC-BY-4.0`) and its URL |
| `contributors` | people or organizations, with `roles` (`creator`, `publisher`, `contributor`) |
| `sources` | where the data came from — title and URL each |
| `citation` | how to cite it; include "(version …)" — update it when you change the title |

Leave `version`, `created`, `modified`, and each resource's `bytes` and `hash`
alone: the scripts set them. Don't touch the `dictionary` resource's `schema`
either — it's a copy of the registry-wide dictionary schema that
`build_schema.py` keeps current.

## Step 5 — Build and validate

```bash
python src/build/build_schema.py datasets/rock-types
python src/validate/validate.py datasets/rock-types
```

`validate.py` checks that

- all five files exist and the metadata has the required fields;
- every column of `data.csv` has a dictionary row, and every dictionary row has a column;
- every value matches its declared type and constraints (enum, required, unique, min/max, foreign keys);
- `schema.json` matches the dictionary;
- `CHANGELOG.md` has an entry for the current version.

Fix what it reports and re-run until it prints `OK`. Common first-run problems:

| message | fix |
|---|---|
| `data.csv columns not in dictionary: [...]` | add a dictionary row for each listed column |
| `dictionary fields not in data.csv: [...]` | typo in `field`, or a column you removed |
| `type is "integer"/"number" ... value "..."` | the column has a non-numeric value — fix the data or change the type to `string` |
| `constraint "enum" is "..."` | a value isn't in `constraints_enum` — extend the list or fix the value |
| `schema.json is out of date` | run `build_schema.py` again |

## Step 6 — Write the changelog entry

`CHANGELOG.md` already has a stub for the first version. Replace the placeholder
with what a user needs to know: how many rows, what's in it, anything unusual
(known issues, columns that are empty in this version, what changed from the
source).

## Step 7 — Commit and push

```bash
git checkout -b add-rock-types
git add datasets/rock-types
git commit -m "rock-types: initial release"
git push -u origin add-rock-types
```

The pre-commit hook stamps today's date as the version and records the file
hashes in `datapackage.json`, then validates; if validation fails the commit is
refused with the reasons. Open a pull request. CI runs the same validation plus
the versioning rule.

When the pull request is merged to `main`, the release workflow

1. tags the commit `rock-types/2026-12-11`,
2. publishes a GitHub Release with `data.csv`, `dictionary.csv`, `schema.json`,
   `datapackage.json` and a zip of all of them attached, and
3. regenerates `registry.json`, `registry.csv` and `docs/index.md`.

Your dataset is now in the catalog and citable by version.

## Afterwards: changing the dataset

Any later change to `data.csv`, `dictionary.csv` or `datapackage.json` is a new
version — that's the rule, and CI enforces it. The workflow is the same as above:
edit, add a `## <date>` entry to the changelog, commit (the hook stamps the new
date), push, merge. The old version stays available under its tag and release.

To check what the next merge would release: `python src/validate/check_versions.py`.

## Classification datasets

Classification systems (Dana, Strunz, Hey's, …) share one structure so they can
be queried the same way. Their `data.csv` begins with these columns, in this order:

`id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri`

followed by scheme-specific extension columns. `parent_id → id` is the recursive
self join; `path` is the materialized root-to-node path.

Export your source with at least `<scheme>_number, rank, label, parent_number`
(plus any extra columns), then generate the table instead of writing it by hand:

```bash
python src/build/new_dataset.py heys-classification --title "Hey's Chemical Index of Minerals"
python src/transform/prepare_classification.py heys_export.csv datasets/heys-classification/data.csv \
    --code-column heys_number --scheme heys
```

Add `--id-column <col>` if the source has stable identifiers; otherwise ids are
deterministic UUID5 values, so re-running on the same source gives the same ids.

For the dictionary, copy the first nine rows (the base columns) from
`datasets/dana-classification/dictionary.csv`, adjust the `code` row's
description to your scheme, and add rows for the extension columns. Then continue
from [Step 4](#step-4--fill-in-the-metadata).

## Checklist

- [ ] dataset id is lowercase-kebab-case and final
- [ ] `data.csv`: UTF-8, header row, clean column names, blanks for missing values
- [ ] `dictionary.csv`: one row per column, every row has a description and a type
- [ ] `datapackage.json`: no `TODO` left; license, contributors, sources, citation filled
- [ ] `CHANGELOG.md`: entry for the version describes the content
- [ ] `python src/validate/validate.py datasets/<id>` prints `OK`
- [ ] committed with the hook enabled, pull request opened
