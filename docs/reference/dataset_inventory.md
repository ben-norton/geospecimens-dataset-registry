# Dataset inventory

Every dataset under `datasets/` that git tracks, as of 2026-12-17 (working tree at commit
`83c6ba6` plus the uncommitted changes listed under [Pending changes](#pending-changes)).
Folders that `.gitignore` excludes are listed separately at the end and are not datasets.

Row and column counts come from `data.csv` (header excluded); sizes are the size of
`data.csv` on disk; "Released" means a `<id>/<version>` tag and GitHub Release exist.
Regenerate the counts with `python src/validate/check_versions.py` (release status) and
`python src/load/stamp.py datasets/<id> --check` (sizes and hashes).

## Summary

| Dataset | Title | Version | Released | Rows | Columns | data.csv | Shape |
|---|---|---|---|---:|---:|---:|---|
| `dana-classification` | Dana Classification (8th edition) | 2026-12-11 | yes | 7,303 | 14 | 2.4 MB | hierarchy |
| `strunz-classification` | Nickel-Strunz Classification (10th edition, MinDat) | 2026-12-11 | yes | 9,547 | 14 | 2.9 MB | hierarchy |
| `meteorite-classifications` | Meteorite Classifications (Weisberg et al. 2006, extended with the Meteoritical Bulletin) | 2026-12-14 | no | 118 | 28 | 80 KB | hierarchy |
| `mineral-names` | Mineral Names | 2026-12-11 | yes | 9,779 | 30 | 8.2 MB | flat table |
| `rock-classifications` | Rock Classifications | 2026-12-11 | yes | 6,070 | 17 | 5.5 MB | flat table, four schemes side by side |
| `geologic-timescales` | Geologic Timescales | 2026-12-16 | no | 3,977 | 27 | 1.8 MB | one row per interval per timescale |
| `geopolitical` | Geopolitical Units | 2026-12-16 | no | 8,362 | 11 | 0.8 MB | three levels in one table, linked by `parent_id` |
| `gk500` | Lithostratigraphic Map of Switzerland (GK500) | 2026-12-14 | no | 23,216 | 13 | 7.1 MB | one row per map polygon |
| `tk500` | Tectonic Map of Switzerland (TK500) | 2026-12-14 | no | 1,555 | 16 | 0.6 MB | one row per map polygon |
| `world-countries` | World Countries (ISO 3166-1, 37 languages) | 2026-12-24 | no | 249 | 40 | 0.1 MB | flat table, one column per language |
| `gadm` | GADM 4.1 Administrative Areas | 2026-12-24 | no | 195,331 | 11 | 15.0 MB | four levels in one table, linked by `parent_id`; `data.csv` DVC-tracked |
| `metsocbulletin` | Meteoritical Bulletin Database | 2026-12-24 | no | 86,885 | 56 | 60.5 MB | flat table; `data.csv` DVC-tracked |
| `geospecimens-vocabularies` | GeoSpecimens SKOS Vocabularies | 2026-12-24 | no | 104 | 41 | 76 KB | flat table, seven schemes side by side |

Nine datasets; four released (all on 2026-12-11), five awaiting their first release.
Every dataset has the five required files (`datapackage.json`, `data.csv`, `dictionary.csv`,
`schema.json`, `CHANGELOG.md`) and a generated `metadata/dcat.csv`, and all nine pass
`validate.py --strict`.

## Optional folders and files

| Dataset | License text in folder | `sources/` | `provenance/` | DVC-tracked (gitignored) |
|---|---|---|---|---|
| `dana-classification` | CC-BY-NC-4.0.txt | – | – | – |
| `strunz-classification` | CC-BY-NC-4.0.txt | – | – | – |
| `meteorite-classifications` | CC-BY-NC-4.0.txt | tree (JSON, TSV), crosswalk TSV, `docs/` (report, Wikidata crosswalk and notes, two helper scripts), `metsocbulletin/` (workbook, notes) | – | `sources/metsocbulletin/metsocbulletin.csv` (60.5 MB) |
| `mineral-names` | CC-BY-NC-4.0.txt | – | export report, source data dictionary (2026-12-04) | – |
| `rock-classifications` | CC-BY-NC-4.0.txt | – | export report, source data dictionary (2026-12-04) | – |
| `geologic-timescales` | CC-BY-NC-4.0.txt | `geologic_timescale_intervals_202612141605.csv` (1.8 MB) | – | – |
| `geopolitical` | CC-BY-NC-4.0.txt | – | three registry exports (countries, first-order, second-order divisions), moved from `sources/` | – |
| `gk500` | swisstopo-OGD-terms-of-use.txt | `gk500_lithostratigraphy.csv` (7.2 MB) | – | `sources/gk500_lithostratigraphy.csv` |
| `tk500` | swisstopo-OGD-terms-of-use.txt | `tk500_tectonic_units.csv` (0.6 MB) | – | – |
| `world-countries` | LICENSE-MIT.txt | `world.csv` (0.1 MB) | – | – |
| `gadm` | GADM-license.txt (summary, points to gadm.org/license.html) | `gadm410_adm0.csv` .. `gadm410_adm3.csv` (20 MB) | – | `data.csv`, `sources/*.csv` |
| `metsocbulletin` | MetBull-terms.txt | – | – | `data.csv` (60.5 MB) |
| `geospecimens-vocabularies` | CC-BY-4.0.txt | seven per-scheme CSVs and `vocabulary_inventory.csv` | – | – |

## Datasets

### dana-classification

New Dana mineral classification, 8th edition: classes, subclasses, groups and species with
Dana numbers and ideal formulas, in the shared classification structure (`id`, `code`,
`rank`, `label`, `parent_id`, `parent_code`, `depth`, `path`, `mineral_name_uri`) plus
`class`, `subclass`, `group`, `species`, `ideal_formula`.

- 79 classes, 366 subclasses, 2,256 groups, 4,602 species. `id` is the registry term GUID.
- Declared license: CC-BY-4.0. Sources: Gaines et al. (1997); GeoSpecimens registry export.
- Known issue: the source reuses Dana numbers 11.01 and 11.05 for 18 subclasses each, so
  `parent_code` is ambiguous for 12 groups. Use `parent_id` for the hierarchy.

### strunz-classification

Nickel-Strunz classification, 10th edition as maintained by MinDat, in the shared
classification structure plus `class`, `division`, `family`, `group`, `mindat_uri`.

- 10 classes, 71 divisions, 357 families, 2,703 groups, 6,406 species.
- `id` is a deterministic UUID5 of (scheme, code, rank, label); the source has no stable id.
- Groups are unnamed in the source (empty `label`). `mineral_name_uri` is empty in this version.
- Declared license: CC-BY-4.0. Source: MinDat.

### meteorite-classifications

Weisberg, McCoy & Krot (2006) as the foundation, extended to finer levels with the
Meteoritical Bulletin Database, with Wikidata equivalences. Shared classification structure
plus 19 extension columns (node kind, MetBull labels and record counts, Wikidata QID, match
type and review flags).

- 118 nodes: 3 divisions, 3 classes, 12 clans, 61 groups, 39 subgroups; 70 from Weisberg
  et al. 2006 and 48 MetBull extensions. Wikidata: 45 exact, 3 close, 1 related match; 69 nodes
  have no item.
- `id` is a UUID5 of the source node key; `code` is that key (e.g. `chondrites/carbonaceous/ci`).
- `sources/` holds the full build lineage: the tree, the MetBull crosswalk, the curator notes,
  and the Wikidata mapping scripts and labels. The MetBull export itself (86,885 records) is
  DVC-tracked and gitignored; only its `.dvc` pointer is in git.
- Declared license: CC-BY-4.0. Sources: Weisberg et al. (2006); Meteoritical Bulletin
  Database export of 2026-09-10; Wikidata as of 2026-10-18.

### mineral-names

Mineral species, varieties, groups and series with English, German and French labels, name
types, IMA status, Dana / Strunz / Hey's numbers, chemistry and type locality. Columns and
dictionary carried over verbatim from the GeoSpecimens registry export.

- 9,779 name records: 5,997 species, 1,870 groups, 1,811 varieties, 101 series.
- Not a hierarchy: `parent_id` is a registry-internal id and does not resolve within the file.
  No Italian labels in this version.
- Values identical to the 2026-12-04 export previously held in `ch-portal-dataset-registry`;
  its export report and the registry's own data dictionary are in `provenance/`.
- Declared license: CC-BY-4.0. Sources: RRUFF, MinDat, Hazen & Morrison (2022).

### rock-classifications

Rock names from four schemes with German, French and Italian labels: BGS Rock
Classification Scheme v3 (3,445), Mindat (2,483), IUGS metamorphic (98), USGS volcanic (44).

- 6,070 entries. A flat table, not a hierarchy: the same name can appear once per scheme.
  Filter on `classification_system` to work with one scheme.
- The export's `endpoint` column is renamed `name_uri`, as in `mineral-names`.
- Declared license: CC-BY-4.0. Sources: BGS (2020), Mindat, Fettes & Desmons (2011), USGS
  Open-File Report 2004-1451.

### geologic-timescales

Intervals of 119 international, regional, bio-, magnetostratigraphic, land-mammal-age and
planetary timescales from 7 publishers, grouped into 8 timescale groups, with en/de/fr/it
labels, ages in Ma, chart colours and per-timescale citation, license and version.

- 3,977 rows, 2,735 distinct intervals (`uuid`). `uuid` repeats for intervals that belong to
  several timescales, so an integer `id` was prepended as the row key.
- Built by `src/transform/prepare_geologic_timescales.py` from the export in `sources/`.
  Case variants of `interval_rank` (`subage`, `subepoch`, `Sub-Epoch`) were normalised.
- Record-level licensing in the `license` column: 1,960 rows CC BY-NC-SA 4.0, 1,305 CC BY 4.0,
  495 MIT, 217 with no license stated. The record-level license takes precedence.
- Declared licenses: CC-BY-4.0, CC-BY-NC-SA-4.0, MIT. Sources: ICS chart v2024/12, GTS 2020,
  Paleobiology Database, Macrostrat, DeepTimeKB, GeoWhen, Gee & Kent (2007).

### geopolitical

ISO 3166-1 countries and territories, first-order administrative divisions and United
States second-order divisions in one table, linked by `parent_id` and distinguished by `level`.

- 8,362 units: 249 countries, 4,892 first-order divisions in 204 countries, 3,221 US
  second-order divisions. 45 countries and territories have no first-order divisions.
- Built by `src/transform/prepare_geopolitical.py`, which stacks the three registry exports,
  drops one duplicate first-order row and repairs 17 double-encoded second-order names.
- Declared license: CC-BY-4.0. Sources: ISO 3166; US Board on Geographic Names.

### gk500

Attribute table of the Geological Map of Switzerland 1:500 000 (swisstopo) joined with the
lithological attributes of the Lithological Map 1:500 000. No geometry.

- 23,216 polygon records; 138 legend units; age (period, epoch, stage), tectonic position
  (domain, subdomain, unit) and lithology per polygon. German values.
- Rows and columns unchanged from the registry export; CRLF converted to LF.
- Known source issue: umlauts are written ae/oe/ue in some columns but not in others.
- Declared licenses: CC-BY-4.0 and swisstopo OGD terms of use (source attribution required).
  The export in `sources/` is DVC-tracked and gitignored; only its `.dvc` pointer is in git.

### tk500

Attribute table of the Tectonic Map of Switzerland 1:500 000, 4th edition 2024 (swisstopo).
No geometry.

- 1,555 polygon records; 9 domains, 122 legend codes; hierarchy domain > subdomain > unit >
  subunit, with paleogeographic origin, lithology, age and rock type.
- `-` in `subdomain` and `unit` means no subdivision at that level, as in the source.
- Declared licenses: CC-BY-4.0 and swisstopo OGD terms of use.

## Excluded by .gitignore

| Path | Rule | What it is |
|---|---|---|
| `datasets/dist/` | `dist/` (root `.gitignore`) | Staging output of `src/load/build_dist.py`: 27 files (a CSV pair and a zip for each of the nine datasets). Rebuildable; not a dataset. |
| `datasets/metsocbulletin/` | `/datasets/metsocbulletin/` (root `.gitignore`, uncommitted) | A DVC pointer and the 60.5 MB Meteoritical Bulletin export. Same MD5 as `datasets/meteorite-classifications/sources/metsocbulletin/metsocbulletin.csv`, so it duplicates that file. Has no `datapackage.json`. |
| `datasets/gk500/sources/gk500_lithostratigraphy.csv` | `sources/.gitignore` written by DVC | Source export of `gk500`; the `.dvc` pointer is tracked. |
| `datasets/meteorite-classifications/sources/metsocbulletin/metsocbulletin.csv` | `metsocbulletin/.gitignore` written by DVC | MetBull export behind `meteorite-classifications`; the `.dvc` pointer is tracked. |

## Changes of 2026-12-24

Four datasets were added on 2026-12-24 (uncommitted at the time of writing), so that every
reference dataset the Swiss Geological Collections Portal pipeline checks against is a
package of this registry. All thirteen pass `validate.py --strict`.

- `world-countries`: the 249 ISO 3166-1 countries with names in 37 languages, from
  world_countries (MIT); `src/transform/prepare_world_countries.py`.
- `gadm`: GADM 4.1 levels 0–3 in one table (195,331 units); `src/transform/prepare_gadm.py`.
  GADM forbids redistribution, so `data.csv` and the four level exports in `sources/` are
  DVC-tracked and gitignored; the metadata, dictionary and schema are in git.
- `metsocbulletin`: the former bare `metsocbulletin.csv` of this folder became `data.csv` with
  a dictionary, metadata and changelog; the file stays DVC-tracked and gitignored (no
  redistribution license is stated by the Meteoritical Society). The root `.gitignore` no
  longer ignores the folder.
- `geospecimens-vocabularies`: the 104 concepts of the seven SKOS vocabularies of
  kos.geospecimens.org in one table; `src/transform/prepare_geospecimens_vocabularies.py`.
- `src/validate/validate.py` skips a dataset whose `data.csv` is DVC-tracked and not checked
  out (`[SKIP]`), instead of failing on the missing file, so CI without the DVC cache passes.

## Pending changes

Uncommitted in the working tree on 2026-12-17, alongside the move of `scripts/` to `src/`:

- `geopolitical`: the three source exports were moved from `sources/` to `provenance/` (staged
  rename). `src/transform/prepare_geopolitical.py` still reads `sources/`, so it will not find
  its inputs until it is pointed at `provenance/` or the files are moved back.
- `geologic-timescales` and `geopolitical`: a `CC-BY-NC-4.0.txt` license text was added.
- `.gitignore`: `/datasets/metsocbulletin/` added (removed again on 2026-12-24, see above).

## Observations

- **License text versus declared license.** Seven datasets (`dana-classification`,
  `strunz-classification`, `meteorite-classifications`, `mineral-names`, `rock-classifications`,
  `geologic-timescales`, `geopolitical`) carry `CC-BY-NC-4.0.txt` (Attribution-NonCommercial)
  in their folder, byte-identical to `licenses/CC-BY-NC-4.0.txt`, while their
  `datapackage.json` declares `CC-BY-4.0` (Attribution). One of the two is wrong for each of
  them; `build_dist.py` bundles the text file, so distributions currently carry the
  NonCommercial text.
- **DVC has no remote.** `.dvc/config` is empty, so the two DVC-tracked exports exist only in
  this clone's cache and on disk. A fresh clone cannot `dvc pull` them.
- **Duplicate MetBull export.** `datasets/metsocbulletin/metsocbulletin.csv` and
  `datasets/meteorite-classifications/sources/metsocbulletin/metsocbulletin.csv` are the same
  file (identical MD5 in their `.dvc` pointers).
- **`validate.py` fails locally on `metsocbulletin`.** Resolved on 2026-12-24: the folder is a
  dataset now and the validator skips a DVC-tracked `data.csv` that is not checked out.
- **Stale script path in released metadata.** The `dictionary` resource description in six
  `datapackage.json` files (`dana-classification`, `strunz-classification`, `mineral-names`,
  `rock-classifications`, `geologic-timescales`, `geopolitical`) still says `scripts/build_schema.py`.
  It was left as is: any change to `datapackage.json` is a new version under the versioning
  rule, and four of those datasets are already released. `new_dataset.py` writes the
  description without a path, so new datasets are unaffected.
