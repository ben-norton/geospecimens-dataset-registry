# Changelog — geopolitical

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-16

- Initial release: 8,362 geopolitical units in one table: 249 countries (`level = country`), 4,892 first-order
  divisions in 204 countries, 3,221 second-order divisions of the United States (50 states, the District of
  Columbia and 6 outlying areas). 45 countries and territories have no first-order divisions in this version.
- Built from the three GeoSpecimens registry exports in `sources/` by `src/transform/prepare_geopolitical.py`,
  which stacks them with a `level` column and links each row to its parent by `parent_id`. Changes to the
  exported values: one exact duplicate first-order row dropped (Juznobanatski District, RS); 17 second-order
  names of Puerto Rico and New Mexico that were double-encoded repaired (`DoÃ±a Ana` → `Doña Ana`);
  CRLF line endings converted to LF.
- Division types are the source's spelling, including `Perfecture`, `Urban Perfecture` and `Rerion`; the same
  name can appear twice in a country with two types (e.g. Albanian counties and districts, Virginia's
  independent cities and counties). `country_bgn_name` is empty for the United States Minor Outlying Islands.
