# Meteorite classification tree — report

| Field | Value |
|---|---|
| **Script** | `src/extend/build_meteorite_classification_tree.py` |
| **Input** | `G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\meteorites_weisberg2006\Meteorites.Weisberg2006.xlsx`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\metsocbulletin\Meteorites.Weisberg2006.MetBull.xlsx`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\metsocbulletin\metsocbulletin.csv`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\resolved_metsoc_nodes.md` |
| **Output** | `G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\meteorite_classification_tree.tsv`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\meteorite_classification_tree.json`<br/>`G:\repos\ypm\emu-data-parser\src\config\authorities\meteorite_classification_tree.json`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\meteorite_classification_crosswalk.tsv`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\unresolved_nodes.tsv`<br/>`G:\repos\ypm\emu-data-parser\data\authorities\meteorites_classification\meteorite_classification_report.md` |

**Command**

```text
python src/extend/build_meteorite_classification_tree.py
```

**Summary**

- **Tree nodes:** 118
- **MetBull classifications resolved / unresolved:** 573 / 19
- **Official MetBull records resolved:** 79,760 of 79,825


## Purpose

One hierarchical classification tree for meteorites. Weisberg et al. (2006) is the foundation; the Meteoritical Bulletin Database (MetBull) extends it to finer levels and supplies the record counts. Every node carries a description and a source (`weisberg2006` or `metsocbulletin`). MetBull classifications that do not fit cleanly are kept out of the tree and listed in `unresolved_nodes.tsv`.

## Sources

- **weisberg2006**: Weisberg, M. K., McCoy, T. J., & Krot, A. N. (2006). Systematics and evaluation of meteorite classification. Meteorites and the Early Solar System II, 19-52. Baseline workbook `data/authorities/meteorites_classification/meteorites_weisberg2006/Meteorites.Weisberg2006.xlsx`, sheet `ClassificationSystem`: 51 rows over the ranks Division > Class > Clan > Group > Subgroup.
- **metsocbulletin**: Meteoritical Bulletin Database, The Meteoritical Society, https://www.lpi.usra.edu/meteor/ (local export metsocbulletin.csv). `metsocbulletin.csv`: 86,885 records (79,825 Official), 592 distinct recommended classifications. `Meteorites.Weisberg2006.MetBull.xlsx`: the crosswalk that parses each classification into group label, petrologic type and qualifiers and proposes a tree node, plus the baseline ChangeLog. Its notes are in `Meteorites.Weisberg2006.MetBull.notes.md`.
- **Curator resolutions**: `resolved_metsoc_nodes.md` (2026-10-17), placements for classifications the first merge left unresolved.

## Process

1. **Foundation.** Each Weisberg row became a path, and every prefix of a path a node, so the classes and clans the rows imply (for example *Ordinary*, *H-L-LL*, *Iron*, *Martian*) are nodes in their own right. Empty columns are skipped, as Weisberg does: R and K sit directly under Chondrites, and most achondrite groups have no class or clan. This gave 70 nodes.
2. **Baseline corrections.** 9 labels were corrected or added, all documented in the MetBull workbook's ChangeLog. Corrected nodes keep the source `weisberg2006` and state the change in `source_note`.
3. **Extension.** Each node the MetBull workbook proposes was accepted only if its parent was already in the tree and it refines that parent: a subgroup, a lithology, a post-2006 group, an ungrouped residual of a Weisberg node, or an intermediate between two groups of one clan. Where the workbook's node is already a Weisberg node, only its MetBull label was attached. Proposals that need a new division, have no petrologic lineage or state only an affinity were rejected.
3b. **Curator resolutions.** 3 nodes were adopted from `resolved_metsoc_nodes.md` for classifications the first merge had left unresolved (see *Adopted resolutions*). They carry the source `metsocbulletin`, and `source_note` cites the resolution.
4. **Mapping.** Every MetBull recommended classification was mapped through the workbook's parse to a node. Petrologic type (`H5`, `CO3.05`, `H4/5`, `L~6`) and qualifiers (`-an`, `-melt breccia`, `-pmict`, `L(LL)` affinity) are facets recorded in the crosswalk, not ranks. So `H5` and `H4/5` both map to H, and a classification with no group (`C3`, `Iron`, `OC`) maps to the node at the level it does name.
5. **Counts.** Record counts were recomputed from the CSV, then checked against the workbook crosswalk and against the CSV totals (see Checks).

## Results

**118 nodes**: 70 from weisberg2006 and 48 from metsocbulletin, at most 5 levels deep.

| Rank | Nodes |
|---|---:|
| Division | 3 |
| Class | 3 |
| Clan | 12 |
| Group | 61 |
| Subgroup | 39 |

**573 of 592 MetBull classifications resolve to a node**, covering 79,760 of 79,825 Official records (99.92%). The other 19 are in `unresolved_nodes.tsv`, holding 65 Official records.

### Top-level nodes

| Node | Source | Descendant nodes | Official records (incl. descendants) |
|---|---|---:|---:|
| Chondrites | weisberg2006 | 35 | 71,567 |
| Primitive Achondrites | weisberg2006 | 19 | 1,608 |
| Differentiated Achondrites | weisberg2006 | 61 | 6,585 |

### Baseline corrections

| Node | Baseline | Now | Note |
|---|---|---|---|
| Chondrites > Carbonaceous > CR > CB > CBa | CB a | CBa | Baseline label 'CB a' corrected to 'CBa'. |
| Chondrites > Carbonaceous > CR > CB > CBb | CB b | CBb | Baseline label 'CB b' corrected to 'CBb'. |
| Chondrites > Carbonaceous > CV-CK > CV > CVoxA | CV a | CVoxA | Baseline label 'CV a' corrected to 'CVoxA'. |
| Chondrites > Carbonaceous > CV-CK > CV > CVoxB | CV b | CVoxB | Baseline label 'CV b' corrected to 'CVoxB'. |
| Chondrites > Carbonaceous > CV-CK > CV > CVred | CV reduced | CVred | Baseline label 'CV reduced' corrected to 'CVred'. |
| Primitive Achondrites > WIN-IAB-IIICD | WIN-IAB-IICD | WIN-IAB-IIICD | Baseline label 'WIN-IAB-IICD' corrected to 'WIN-IAB-IIICD'. |
| Primitive Achondrites > WIN-IAB-IIICD > IIICD | IICD | IIICD | Baseline label 'IICD' corrected to 'IIICD'. |
| Differentiated Achondrites > Iron > IIC | IICD | IIC | Baseline listed 'IICD' here, a duplicate of the IIICD typo; read as the IIC group, which Weisberg et al. (2006) lists and the baseline omits. |
| Differentiated Achondrites > Iron > IIF | (absent) | IIF | Added: Weisberg et al. (2006) iron group missing from the baseline workbook. |

### Extension nodes (48)

| Node | Rank | Kind | MetBull label | Official records |
|---|---|---|---|---:|
| Chondrites > Carbonaceous > CV-CK > CV > CVox | Subgroup | taxon | CVox | 65 |
| Chondrites > Carbonaceous > CL | Group | taxon | CL | 7 |
| Chondrites > Carbonaceous > C-ung | Group | ungrouped | C-ung | 92 |
| Chondrites > Ordinary > H-L-LL > H/L | Group | intermediate | H/L | 58 |
| Chondrites > Ordinary > H-L-LL > L/LL | Group | intermediate | L/LL | 132 |
| Chondrites > Chondrite-ung | Group | ungrouped | Chondrite-ung | 23 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-MG | Subgroup | taxon | Iron, IAB-MG | 139 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLL | Subgroup | taxon | Iron, IAB-sLL | 37 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLM | Subgroup | taxon | Iron, IAB-sLM | 14 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLH | Subgroup | taxon | Iron, IAB-sLH | 16 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sHL | Subgroup | taxon | Iron, IAB-sHL | 22 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sHH | Subgroup | taxon | Iron, IAB-sHH | 6 |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-ung | Subgroup | ungrouped | Iron, IAB-ung | 71 |
| Primitive Achondrites > Enstatite achondrite | Group | taxon | Enst achon | 13 |
| Primitive Achondrites > Enstatite achondrite > Enstatite achondrite-ung | Subgroup | ungrouped |  | 9 |
| Primitive Achondrites > Achondrite-prim-ung | Group | ungrouped | Achondrite-prim-ung | 13 |
| Differentiated Achondrites > HED > Diogenite > Olivine diogenite | Subgroup | taxon | Diogenite-olivine | 35 |
| Differentiated Achondrites > HED > Eucrite > Cumulate eucrite | Subgroup | taxon | Eucrite-cm | 61 |
| Differentiated Achondrites > HED > Eucrite > Mg-rich eucrite | Subgroup | taxon | Eucrite-Mg rich | 3 |
| Differentiated Achondrites > Iron > IIG | Group | taxon | Iron, IIG | 6 |
| Differentiated Achondrites > Iron > Ungrouped iron | Group | ungrouped | Iron, ungrouped | 162 |
| Differentiated Achondrites > Lunar > Anorthosite | Subgroup | taxon | Lunar (anorth) | 85 |
| Differentiated Achondrites > Lunar > Basalt | Subgroup | taxon | Lunar (basalt) | 33 |
| Differentiated Achondrites > Lunar > Basaltic breccia | Subgroup | taxon | Lunar (bas. breccia) | 23 |
| Differentiated Achondrites > Lunar > Basalt/anorthosite breccia | Subgroup | taxon | Lunar (bas/anor) | 3 |
| Differentiated Achondrites > Lunar > Basalt/gabbro breccia | Subgroup | taxon | Lunar (bas/gab brec) | 3 |
| Differentiated Achondrites > Lunar > Feldspathic breccia | Subgroup | taxon | Lunar (feldsp. breccia) | 370 |
| Differentiated Achondrites > Lunar > Feldspathic melt breccia | Subgroup | taxon | Lunar (feldsp. melt breccia) | 7 |
| Differentiated Achondrites > Lunar > Feldspathic melt rock | Subgroup | taxon | Lunar (feldsp. melt rock) | 3 |
| Differentiated Achondrites > Lunar > Fragmental breccia | Subgroup | taxon | Lunar (frag. breccia) | 53 |
| Differentiated Achondrites > Lunar > Gabbro | Subgroup | taxon | Lunar (gabbro) | 16 |
| Differentiated Achondrites > Lunar > Melt breccia | Subgroup | taxon | Lunar (melt breccia) | 60 |
| Differentiated Achondrites > Lunar > Norite | Subgroup | taxon | Lunar (norite) | 1 |
| Differentiated Achondrites > Lunar > Olivine gabbro | Subgroup | taxon | Lunar (olivine gabbro) | 1 |
| Differentiated Achondrites > Lunar > Olivine gabbronorite | Subgroup | taxon | Lunar (olivine gabbronorite) | 1 |
| Differentiated Achondrites > Lunar > Troctolite | Subgroup | taxon | Lunar (troct) | 4 |
| Differentiated Achondrites > Lunar > Troctolitic anorthosite | Subgroup | taxon | Lunar (troct. anorth.) | 17 |
| Differentiated Achondrites > Lunar > Troctolitic anorthosite melt breccia | Subgroup | taxon | Lunar (troct. anorth. melt breccia) | 5 |
| Differentiated Achondrites > Lunar > Troctolitic melt breccia | Subgroup | taxon | Lunar (troct. melt breccia) | 13 |
| Differentiated Achondrites > Lunar > Troctolitic melt rock | Subgroup | taxon | Lunar (troct. melt rock) | 3 |
| Differentiated Achondrites > Martian > Polymict breccia | Group | taxon | Martian (polymict breccia) | 18 |
| Differentiated Achondrites > Martian > Augite basalt | Group | taxon | Martian (augite basalt) | 1 |
| Differentiated Achondrites > Martian > Vesicular basalt | Group | taxon | Martian (vesicular basalt) | 1 |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-A | Subgroup | taxon | Mesosiderite-A | 46 |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-B | Subgroup | taxon | Mesosiderite-B | 28 |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-C | Subgroup | taxon | Mesosiderite-C | 16 |
| Differentiated Achondrites > Pallasite > Ungrouped pallasite | Group | ungrouped | Pallasite, ungrouped | 17 |
| Differentiated Achondrites > Achondrite-ung | Group | ungrouped |  | 177 |

### Adopted resolutions (3)

From `resolved_metsoc_nodes.md`. In that file, *Achondrite* means Weisberg's Achondrites division, labelled *Differentiated Achondrites* in this tree; Aubrite and Angrite are Groups directly beneath it, so Achondrite-ung is placed there at rank Group.

| Node | Rank | Kind | MetBull classifications | Official records |
|---|---|---|---|---:|
| Differentiated Achondrites > Achondrite-ung | Group | ungrouped | Achondrite-ung | 177 |
| Primitive Achondrites > Enstatite achondrite | Group | taxon | Enst achon | 13 |
| Primitive Achondrites > Enstatite achondrite > Enstatite achondrite-ung | Subgroup | ungrouped | Enst achon-ung | 9 |

### Unresolved classifications

| Category | Classifications | Records (all) | Official records | Why |
|---|---:|---:|---:|---|
| affinity_only | 1 | 4 | 4 | MetBull states only an affinity ('brachinite-like') and deliberately does not assign these to the brachinite group, so a child node under Brachinite would assert a membership MetBull withholds. |
| no_petrologic_lineage | 6 | 6,167 | 61 | A MetBull catch-all with no petrologic lineage (no division, class or group). The workbook's new division 'Unclassified meteorites' is not part of Weisberg et al. (2006). |
| not_a_meteorite | 12 | 696 | 0 | Not a meteorite classification (MetBull status label for a pseudometeorite, terrestrial rock, crater, doubtful or discredited record). |

Rejected workbook nodes: `Achondrites (unassigned)`, `Unclassified meteorites`, `Achondrites (unassigned) > Achondrite-ung`, `Unclassified meteorites > Stone, unclassified`, `Unclassified meteorites > Stony iron`, `Unclassified meteorites > Impact melt breccia`, `Unclassified meteorites > Fusion crust`, `Unclassified meteorites > Relict meteorite`, `Unclassified meteorites > Unknown`, `Primitive Achondrites > Brachinite > Brachinite-like`. `Achondrites (unassigned)` stays rejected as a division; its one classification, Achondrite-ung, is placed by the curator resolutions instead.

## Checks

| Check | Value |
|---|---:|
| MetBull records in CSV | 86,885 |
| Official records in CSV | 79,825 |
| Distinct MetBull classifications in CSV | 592 |
| Classifications in CSV missing from the crosswalk | 0 |
| Crosswalk rows whose counts differ from the CSV | 0 |
| Official records resolved + unresolved - CSV | 0 |
| Adopted classifications not mapped | 0 |

Each classification's counts in the workbook crosswalk match the CSV exactly, and resolved plus unresolved Official records add up to the CSV's Official total, so no record is lost or counted twice.

## Notes and open points

- **Descriptions** are short summaries written for this tree. Weisberg nodes summarise the characterisation given in Weisberg et al. (2006); MetBull nodes describe the MetBull classification, drawing on the workbook's node notes. They are not verbatim quotations. The paper's text is not in the repository, and the MetBull website could not be reached when the workbook was built.
- **No MetBull records** for two Weisberg nodes, kept as published: *IIICD* (MetBull files former IIICD irons within the IAB complex) and *Pyroxene Pallasite* (filed as `Pallasite, ungrouped`).
- **Intermediates** H/L and L/LL are kept as nodes under the H-L-LL clan, which is their lowest common ancestor. `CH/CBb` and `Acapulcoite/lodranite` map to their clan node (CR, ACA-LOD) because the workbook proposes no node for them.
- **Petrologic type** is a facet, not a rank, as in the workbook and in `mappings/human_made_object/data/meteorite_classification_reconciliation.tsv`. Adding it as a sixth level would be a straightforward extension.
- **Unresolved** rows carry the workbook's proposed placement (`proposed_node`). To accept one, add it to `ADOPTED` in the script (and to `resolved_metsoc_nodes.md`) and re-run.
