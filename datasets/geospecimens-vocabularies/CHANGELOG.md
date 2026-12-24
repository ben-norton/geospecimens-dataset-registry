# Changelog — geospecimens-vocabularies

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-24

- Initial package: 104 concepts of 7 SKOS concept schemes of kos.geospecimens.org, as published on 2026-12-14:
  Aggregate Form (26); Geological Material Assertion Types (17); Geological Specimen Material Category (16); Geological Specimen Name Type (19); Hazard Types (6); Luster (12); Specimen Part Proportion (8).
- Built from the per-scheme CSV exports and `vocabulary_inventory.csv` in `sources/` by
  `src/transform/prepare_geospecimens_vocabularies.py`, which stacks them with a `vocabulary` column (the scheme's
  name) and prepends an integer `id`; the export's `id`, the concept's local identifier, is `concept_id`. The byte order
  mark of the exports is dropped. No value was changed; multi-valued cells keep the exports' `|` separator.
- Until this package the exports were held as `data/authorities/vocabularies/<scheme>.csv` in the ch-geo-portal pipelines.
