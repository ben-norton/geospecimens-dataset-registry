# Changelog — world-countries

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-24

- Initial package: 249 ISO 3166-1 countries and territories with their codes and short names in 37 languages,
  one column per language; no empty cell.
- Built from `sources/world.csv` (world_countries, release of August 2026) by `src/transform/prepare_world_countries.py`.
  Changes to the exported values: columns `d`, `alpha2`, `alpha3` renamed `iso3166_numeric`, `iso3166_a2`, `iso3166_a3`
  (the names the geopolitical dataset uses) and `zh-tw` renamed `zh_tw` (a field name cannot carry a hyphen); the
  alpha-2 and alpha-3 codes written in upper case. No name was changed.
- Until this package the table was held as `data/authorities/geopolitical/world.csv` in the ch-geo-portal pipelines.
