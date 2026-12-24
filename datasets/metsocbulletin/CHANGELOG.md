# Changelog — metsocbulletin

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-24

- Initial package: 86,885 entries of the Meteoritical Bulletin Database as exported on 2026-09-10 (Official 79,825, Provisional 6,185, Pseudo 299, Doubtful 193, Crater 190, Relict 99),
  56 columns; 1,421 observed falls. Values as scraped; no column was renamed, typed or changed. The row key is
  `code`, the Database's record number.
- Until this version the file lay in this folder as `metsocbulletin.csv` (DVC-tracked, the whole folder ignored by
  git) without metadata or dictionary; the same export is `datasets/meteorite-classifications/sources/metsocbulletin/metsocbulletin.csv`.
- Licensing: the Meteoritical Society states no redistribution license for the Database (MetBull-terms.txt).
  `data.csv` is tracked with DVC and ignored by git, so no release carries it; `src/validate/validate.py` skips the
  dataset where `data.csv` is not checked out.
