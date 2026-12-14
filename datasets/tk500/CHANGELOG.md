# Changelog — tk500

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-14

- Initial release: 1,555 polygon records of the Tectonic Map of Switzerland 1:500 000 (TK500, 4th edition,
  2024): 9 domains, 122 legend codes.
- Transformed from the GeoSpecimens registry export `tk500_tectonic_units.csv` (kept in `sources/`).
  Rows and columns unchanged; line endings converted from CRLF to LF, and the trailing space removed
  from the origin value `Valaisan Basin` (63 rows).
- `-` in subdomain and unit means the polygon has no subdivision at that level, as in the source.
