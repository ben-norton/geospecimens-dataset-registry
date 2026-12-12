# Data dictionary for `rock_classifications_20261204.csv` - 2026-12-04

## Provenance

- **Script:** `scratchpad/export_rock_classifications_dictionary.py (one-off, not in the repository)`
- **Command:** `python C:\Users\norto\AppData\Local\Temp\claude\s\415218912109\scratchpad\export_rock_classifications_dictionary.py `
- **Run:** 2026-12-04 10:11:36
- **Source:** mysql://geospecimensdbu:***@mysql.geospecimens.org:3306/geospecimens_data_registry, table `registry_database_dictionary`, read only
- **Driver:** pymysql
- **Describes:** `data/rock_classifications/rock_classifications_20261204.csv` (17 columns), produced by `src/sql/SELECT_rock_classifications.sql` in ch-geo-portal-data-pipeline
- **Target:** `data/rock_classifications/rock_classifications_data_dictionary_20261204.csv`
- **Transaction ledger:** `logs/database_transaction_log.log` in ch-geo-portal-data-pipeline

## Layout

One row per column of the data CSV, in the CSV's column order. `csv_column` is the header as it appears in the data CSV and `source_expression` the SELECT-list expression that produced it (`rc` = `rock_classifications`, `cs` = `classification_systems`). The remaining columns are the matching row of `registry_database_dictionary`, every column except the surrogate key `id`, verbatim: `column_name` and `table_name` therefore name the registry column, which differs from `csv_column` for the four columns renamed in the SELECT.

| csv_column | source_expression | registry table | registry column | column_datatype |
|---|---|---|---|---|
| `uuid` | `rc.uuid` | rock_classifications | uuid | char(36) |
| `name` | `rc.name` | rock_classifications | name | varchar(100) |
| `label_de` | `rc.label_de` | rock_classifications | label_de | varchar(255) |
| `label_fr` | `rc.label_fr` | rock_classifications | label_fr | varchar(255) |
| `label_it` | `rc.label_it` | rock_classifications | label_it | varchar(255) |
| `name_type` | `rc.name_type` | rock_classifications | name_type | varchar(1024) |
| `classification_code` | `rc.classification_code` | rock_classifications | classification_code | varchar(1024) |
| `description` | `rc.description` | rock_classifications | description | text |
| `source` | `rc.source` | rock_classifications | source | varchar(1000) |
| `source_uri` | `rc.source_uri` | rock_classifications | source_uri | varchar(255) |
| `translation_notes` | `rc.translation_notes` | rock_classifications | translation_notes | text |
| `translation_sources` | `rc.translation_sources` | rock_classifications | translation_sources | text |
| `classification_system` | `cs.title AS classification_system` | classification_systems | title | varchar(255) |
| `classification_system_citation` | `cs.citation AS classification_system_citation` | classification_systems | citation | text |
| `classification_system_version` | `cs.version AS classification_system_version` | classification_systems | version | varchar(255) |
| `year_published` | `cs.year_published` | classification_systems | year_published | int |
| `endpoint` | `CONCAT('https://geospecimens.org/api/v1/catalog/resource/rock-classification/', rc.uuid) AS endpoint` | - | endpoint | varchar(292) |

## Notes

- `endpoint` is not a registry column: its row was **written by hand** in the script named above (`object_type` = `derived`, `uuid` empty) and describes the `CONCAT` in the SELECT.
- The twelve `rock_classifications` rows include the five added to the dictionary on 2026-12-04 (`label_de`, `label_fr`, `label_it`, `translation_notes`, `translation_sources`).
- `rock_classifications.id`, `classification_systems.id` and the other `classification_systems` columns the SELECT does not use are not in this file.
- NULL was written as an empty cell, timestamps in ISO form; UTF-8, CRLF, no byte-order mark, written atomically.
- The database was only read.
- The same rows come from `src/sql/SELECT_rock_classifications_data_dictionary.sql` in ch-geo-portal-data-pipeline, which carries a leading `position` column; it was checked against this file after the run.
