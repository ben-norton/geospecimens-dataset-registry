# Changelog — rock-classifications

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-11

- Initial release: 6,070 rock classification entries from four schemes — BGS Rock
  Classification Scheme version 3 (3,445), Mindat rock classification (2,483), IUGS
  metamorphic classification (98) and USGS volcanic materials (44).
- Transformed from the GeoSpecimens registry export `rock_classifications_20261204.csv`
  (2026-12-04), previously held in `ch-portal-dataset-registry`. The export's `endpoint`
  column is renamed `name_uri` and placed after `uuid`, as in `mineral-names`; line endings
  are LF (including the line breaks inside the USGS citation). All other values are unchanged.
- Labels: label_de, label_fr, label_it, filled together for 5,740 entries; the 330 without
  labels include all 98 IUGS entries. Italian labels date from 2026-10-27.
- The export report and the registry's own data dictionary for this export are in `provenance/`.
