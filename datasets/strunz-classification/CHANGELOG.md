# Changelog — strunz-classification

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-11

- Initial release: 9,547 nodes (10 classes, 71 divisions, 357 families, 2,703 groups, 6,406 species).
- Normalized to the shared classification structure (id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri) with Strunz-specific extensions (class, division, family, group, mindat_uri).
- `id` is a deterministic UUID5 of (scheme, code, rank, label); the source has no stable identifier.
- Groups are unnamed in the source (empty `label`); species may attach directly to a family, division or class.
- `mineral_name_uri` is empty in this version; a future version will link species to mineral-names via MinDat ids.
