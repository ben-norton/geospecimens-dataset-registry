# Changelog — gk500

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-14

- Initial release: 23,216 polygon records of the Geological Map of Switzerland 1:500 000 (GK500)
  with the lithological attributes of the Lithological Map of Switzerland 1:500 000; 138 legend units.
- Transformed from the GeoSpecimens registry export `gk500_lithostratigraphy.csv` (kept in `sources/`).
  Rows and columns unchanged; line endings converted from CRLF to LF. No values needed trimming.
- Known source issues, left as published: umlauts are written ae/oe/ue in formation_name, lithology,
  period, epoch, stage, domain, subdomain and unit, but not in formation_petrology, origin and
  dominant_rock_type; the epoch value `Obertrias (Keuper` lacks its closing parenthesis; two values
  contain a double space.
