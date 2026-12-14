# Changelog — meteorite-classifications

Versions are dates (`YYYY-MM-DD`). Newest first.

## 2026-12-14

- Initial release: 118 nodes (3 divisions, 3 classes, 12 clans, 61 groups, 39 subgroups),
  70 from Weisberg et al. (2006) and 48 extensions from the Meteoritical Bulletin Database.
- Built from the meteorite classification tree of 2026-10-18 (`sources/meteorite_classification_tree.json`)
  and normalized to the shared classification structure (id, code, rank, label, parent_id,
  parent_code, depth, path, mineral_name_uri) with meteorite-specific extensions.
- `id` is a UUID5 of the source node key; `code` is the source node key (e.g. `chondrites/carbonaceous/ci`).
  Ranks are lower-cased and `depth` starts at 0 (the source counts from 1). `mineral_name_uri` is always empty.
- 9 Weisberg labels corrected (CBa, CBb, CVoxA, CVoxB, CVred, WIN-IAB-IIICD, IIICD, IIC, IIF), each
  stated in `source_note`.
- Record counts are from the MetBull export of 2026-09-10: 573 of 592 recommended classifications map
  to a node, covering 79,760 of 79,825 Official records. The 19 unresolved classifications are not in
  the tree (see `sources/docs/unresolved_nodes.tsv`).
- Wikidata: 45 exactMatch, 3 closeMatch, 1 relatedMatch (CO, flagged for review); 69 nodes have no item.
