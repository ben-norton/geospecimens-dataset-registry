# Changelog — geologic-timescales

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-16

- Initial release: 3,977 rows, one per interval per timescale; 2,735 distinct intervals (`uuid`) in 119
  timescales (`title`) of 7 publishers, grouped into 8 timescale groups.
- Transformed from the GeoSpecimens registry export `geologic_timescale_intervals_202612141605.csv`
  (kept in `sources/`) by `src/transform/prepare_geologic_timescales.py`: an integer `id` column was prepended
  as the row key, because `uuid` repeats for intervals that belong to several timescales; the case variants
  `subage`, `subepoch` and `Sub-Epoch` of `interval_rank` were normalised to `Subage` and `Subepoch`
  (82 rows). All other values are as exported.
- Licensing is per timescale: see the `license` column. 1,305 rows CC BY 4.0, 1,960 rows CC BY-NC-SA 4.0
  (Paleobiology Database, PaleoEarthLabs), 495 rows MIT (DeepTimeKB); the 217 GeoWhen rows carry no license
  statement in the source.
- Known issues, kept as published: `start_qualifier` and `end_qualifier` are empty in every row; `duration`
  is negative for Greenlandian in Geologic Time Scale 2020 (-0.07); `end_verbatim` is empty for Phanerozoic
  in the International Chronostratigraphic Timescale; 3 timescales (18 rows) have no `timescale_group_name`
  and 4 (76 rows) no spatial coverage; `start_uncertainty`/`end_uncertainty` are strings because 5 values are
  asymmetric ranges (`+5/-30`).
