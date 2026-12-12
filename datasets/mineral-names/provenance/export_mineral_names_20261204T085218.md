# Export `mineral_names` and its data dictionary - 2026-12-04

## Provenance

- **Script:** `src/extract/export_mineral_names.py`
- **Command:** `python src/extract/export_mineral_names.py --out-dir G:/repos/ch-portal-dataset-registry/data/mineral_names`
- **Run:** 2026-12-04 08:52:18
- **Mode:** real run (a --dry-run writes no report)
- **Source:** mysql://geospecimensdbu:***@mysql.geospecimens.org:3306/geospecimens_data_registry
- **Connection read from:** `.env` (`DB_TYPE=mysql`)
- **Driver:** pymysql
- **Targets:** `../ch-portal-dataset-registry/data/mineral_names/mineral_names_20261204.csv`, `../ch-portal-dataset-registry/data/mineral_names/mineral_names_data_dictionary_20261204.csv`
- **Transaction ledger:** `logs/database_transaction_log.log`, entry [0001]

## Counts

| File | Rows | Columns | Bytes |
|---|---|---|---|
| `../ch-portal-dataset-registry/data/mineral_names/mineral_names_20261204.csv` | 9779 | 32 | 8617838 |
| `../ch-portal-dataset-registry/data/mineral_names/mineral_names_data_dictionary_20261204.csv` | 35 | 17 | 19182 |

## 1. `mineral_names` with endpoint

Every column of the table except the surrogate key `id`, in the table's own order, followed by `endpoint`: the base URL `https://geospecimens.org/api/v1/catalog/resource/mineral-name/` with the row's `uuid` appended. A row whose `uuid` is NULL gets a NULL (empty) endpoint, because `CONCAT` returns NULL for a NULL argument. 0 of 9779 rows were affected.

```sql
SELECT
    `uuid`,
    `name`,
    `label_en`,
    `label_de`,
    `label_fr`,
    `translation_remarks`,
    `name_variant_type`,
    `name_variant`,
    `name_variant_label`,
    `name_type`,
    `name_type_uri`,
    `sources`,
    `remarks`,
    `description`,
    `chemical_formula`,
    `variety_of_name`,
    `heys_number`,
    `dana_number`,
    `strunz_mindat_number`,
    `variety_of_name_type`,
    `ima_number`,
    `ima_status`,
    `chemistry_elements`,
    `crystal_systems`,
    `paragenetic_modes`,
    `oldest_known_age`,
    `type_locality`,
    `mindat_resource_url`,
    `parent_id`,
    `updated_at`,
    `created_at`,
    CONCAT('https://geospecimens.org/api/v1/catalog/resource/mineral-name/', `uuid`) AS `endpoint`
FROM `mineral_names`
ORDER BY `id`
```

**Values** is cells carrying something other than whitespace, **empty** the rest of the 9779 rows, of which **NULL** were null in the table rather than an empty string. **Longest** is characters in the widest cell.

| # | Column | Values | Empty | NULL | Longest |
|---|---|---|---|---|---|
| 1 | `uuid` | 9779 | 0 | 0 | 36 |
| 2 | `name` | 9779 | 0 | 0 | 88 |
| 3 | `label_en` | 6831 | 2948 | 2948 | 37 |
| 4 | `label_de` | 6820 | 2959 | 2959 | 35 |
| 5 | `label_fr` | 6514 | 3265 | 3265 | 37 |
| 6 | `translation_remarks` | 6831 | 2948 | 2948 | 612 |
| 7 | `name_variant_type` | 9779 | 0 | 0 | 7 |
| 8 | `name_variant` | 7867 | 1912 | 1912 | 16 |
| 9 | `name_variant_label` | 9779 | 0 | 0 | 16 |
| 10 | `name_type` | 9779 | 0 | 0 | 16 |
| 11 | `name_type_uri` | 9779 | 0 | 0 | 79 |
| 12 | `sources` | 9779 | 0 | 0 | 132 |
| 13 | `remarks` | 587 | 9192 | 9192 | 67 |
| 14 | `description` | 6456 | 3323 | 3322 | 31423 |
| 15 | `chemical_formula` | 5775 | 4004 | 4004 | 89 |
| 16 | `variety_of_name` | 1811 | 7968 | 7968 | 50 |
| 17 | `heys_number` | 3074 | 6705 | 6705 | 14 |
| 18 | `dana_number` | 4685 | 5094 | 5094 | 13 |
| 19 | `strunz_mindat_number` | 5160 | 4619 | 4619 | 10 |
| 20 | `variety_of_name_type` | 1811 | 7968 | 7968 | 14 |
| 21 | `ima_number` | 4630 | 5149 | 5149 | 32 |
| 22 | `ima_status` | 5888 | 3891 | 3782 | 51 |
| 23 | `chemistry_elements` | 5992 | 3787 | 3787 | 37 |
| 24 | `crystal_systems` | 5634 | 4145 | 4145 | 53 |
| 25 | `paragenetic_modes` | 5636 | 4143 | 4143 | 1275 |
| 26 | `oldest_known_age` | 4400 | 5379 | 5379 | 4 |
| 27 | `type_locality` | 5815 | 3964 | 3782 | 76 |
| 28 | `mindat_resource_url` | 5498 | 4281 | 4281 | 38 |
| 29 | `parent_id` | 2277 | 7502 | 7502 | 6 |
| 30 | `updated_at` | 9779 | 0 | 0 | 19 |
| 31 | `created_at` | 9779 | 0 | 0 | 19 |
| 32 | `endpoint` | 9779 | 0 | 0 | 98 |

## 2. Data dictionary from `registry_database_dictionary`

The rows of `registry_database_dictionary` whose `table_name` is `mineral_names`, every column except the surrogate key `id`, in `id` order.

```sql
SELECT
    `uuid`,
    `column_name`,
    `column_label`,
    `column_description`,
    `column_datatype`,
    `is_nullable`,
    `table_name`,
    `table_label`,
    `table_description`,
    `database_name`,
    `object_type`,
    `has_model`,
    `model_name`,
    `history_note`,
    `usage_note`,
    `created_at`,
    `updated_at`
FROM `registry_database_dictionary`
WHERE `table_name` = 'mineral_names'
ORDER BY `id`
```

**Values** is cells carrying something other than whitespace, **empty** the rest of the 35 rows, of which **NULL** were null in the table rather than an empty string. **Longest** is characters in the widest cell.

| # | Column | Values | Empty | NULL | Longest |
|---|---|---|---|---|---|
| 1 | `uuid` | 35 | 0 | 0 | 36 |
| 2 | `column_name` | 34 | 1 | 1 | 20 |
| 3 | `column_label` | 34 | 1 | 1 | 20 |
| 4 | `column_description` | 14 | 21 | 1 | 172 |
| 5 | `column_datatype` | 34 | 1 | 1 | 15 |
| 6 | `is_nullable` | 34 | 1 | 1 | 3 |
| 7 | `table_name` | 35 | 0 | 0 | 13 |
| 8 | `table_label` | 35 | 0 | 0 | 13 |
| 9 | `table_description` | 35 | 0 | 0 | 323 |
| 10 | `database_name` | 35 | 0 | 0 | 26 |
| 11 | `object_type` | 35 | 0 | 0 | 6 |
| 12 | `has_model` | 35 | 0 | 0 | 1 |
| 13 | `model_name` | 0 | 35 | 35 | 0 |
| 14 | `history_note` | 2 | 33 | 33 | 51 |
| 15 | `usage_note` | 0 | 35 | 35 | 0 |
| 16 | `created_at` | 35 | 0 | 0 | 19 |
| 17 | `updated_at` | 35 | 0 | 0 | 19 |

### Columns described

| column_name | column_datatype | is_nullable |
|---|---|---|
| `name` | varchar(255) | YES |
| `name_type` | varchar(100) | YES |
| `name_type_label` | varchar(255) | YES |
| `sources` | varchar(1000) | YES |
| `remarks` | text | YES |
| `description` | text | YES |
| `chemical_formula` | varchar(1255) | YES |
| `variety_of_name` | varchar(100) | YES |
| `variety_of_name_type` | varchar(100) | YES |
| `ima_number` | varchar(100) | YES |
| `ima_status` | varchar(100) | YES |
| `chemistry_elements` | varchar(255) | YES |
| `crystal_systems` | varchar(100) | YES |
| `paragenetic_modes` | text | YES |
| `oldest_known_age` | varchar(100) | YES |
| `type_locality` | varchar(255) | YES |
| `source_table_name` | varchar(100) | YES |
| `mindat_resource_url` | varchar(255) | YES |
| `heys_number` | varchar(100) | YES |
| `dana_number` | varchar(100) | YES |
| `strunz_mindat_number` | varchar(100) | YES |
| `` |  |  |
| `id` | bigint unsigned | NO |
| `uuid` | char(36) | YES |
| `label_en` | text | YES |
| `label_de` | text | YES |
| `label_fr` | text | YES |
| `translation_remarks` | text | YES |
| `name_variant_type` | varchar(100) | YES |
| `name_variant` | varchar(100) | YES |
| `name_variant_label` | varchar(255) | YES |
| `name_type_uri` | varchar(100) | YES |
| `parent_id` | bigint unsigned | YES |
| `updated_at` | timestamp | YES |
| `created_at` | timestamp | YES |

## Notes

- `NULL` was written as an empty cell, booleans as `true`/`false`, dates and timestamps in ISO form, as `src/load/database_to_csv.py` writes them.
- Both files are UTF-8 with CRLF line endings, no byte-order mark, quoted only where a field needs it, and were written atomically.
- The database was only read: one transaction, SELECTs only, committed without writing.
