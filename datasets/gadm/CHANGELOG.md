# Changelog — gadm

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-24

- Initial package: 195,331 administrative units in one table: 263 countries (`level` 0), 3,660 first-order
  divisions (level 1), 47,216 second-order (level 2) and 144,192 third-order divisions (level 3), linked by `parent_id`.
- Built from the four per-level exports `gadm410_adm0.csv` .. `gadm410_adm3.csv` of the GADM 4.1 geopackage in
  `sources/` by `src/transform/prepare_gadm.py`, which stacks them with a `level` column and unifies the per-level
  column names (`type`, `type_en`, `alt_names`). Changes to the exported values: 4 placeholder rows whose id was `NA`
  or `?` dropped (export fids 974 and 3356 at level 1, 41340 at level 2, 19351 at level 3); `NA` written as an empty
  cell; the parent of 3 United Kingdom units (GBR.1.6_1 Blackpool, GBR.3.27_1 Shetland Islands, GBR.1.36.16_1
  Hillingdon) derived from the id because the export said `NA`. Every other value is as exported; 2,071 level-1 rows
  carry an ISO 3166-2 code, 28,383 rows carry alternate names, 2927 units have no name (GADM `NA`).
- Licensing: GADM permits academic and other non-commercial use and no redistribution without permission
  (https://gadm.org/license.html). `data.csv` and `sources/*.csv` are tracked with DVC and ignored by git, so no
  release carries them; `src/validate/validate.py` skips the dataset where `data.csv` is not checked out.
