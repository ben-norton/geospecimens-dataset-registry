# Changelog — dana-classification

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-11

- Initial release: 7,303 nodes (79 classes, 366 subclasses, 2,256 groups, 4,602 species).
- Normalized to the shared classification structure (id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri) with Dana-specific extensions (class, subclass, group, species, ideal_formula).
- `id` is the registry term GUID of the node.
- Known issue: the source reuses Dana numbers 11.01 and 11.05 for 18 subclasses each; `parent_id` was resolved to the nearest preceding subclass in source order (12 groups affected). Use `parent_id`, not `parent_code`, for the hierarchy.
