# Meteorite Classification: Weisberg et al. (2006) extended with the Meteoritical Bulletin Database

Companion notes to `Meteorites.Weisberg2006.MetBull.xlsx` (version 20261016).

## Sources

- **Baseline:** Weisberg, M. K., McCoy, T. J., & Krot, A. N. (2006). Systematics and evaluation of meteorite classification. *Meteorites and the Early Solar System II*, 19, 19–52.
- **Extension:** Meteoritical Bulletin Database (MetBull), The Meteoritical Society, https://www.lpi.usra.edu/meteor/ . Local export `emu-data-parser/data/authorities/metsocbulletin/metsocbulletin.csv`, file dated 2026-09-10: 86,885 records, 592 distinct recommended classifications. The live site was not reachable (Cloudflare bot check), so the local export was used.

## Approach

- The Weisberg tree (Division › Class › Clan › Group › Subgroup) is kept as the baseline and extended so every MetBull recommended classification maps to a node.
- MetBull strings combine a group label with a petrologic type and optional qualifiers (e.g. `L(LL)3.05`, `Eucrite-melt breccia-an`, `Iron, IAB-sLL`). The group label maps to a tree node. Petrologic type and qualifiers are recorded as facets, not ranks, so the 592 strings don't each become a node.
- The tree grows from 51 to 118 nodes. Notable additions:
  - CL chondrites, the H/L and L/LL intermediates and the CVox subgroup.
  - The six IAB-complex subgroups and the IIG iron group.
  - 19 lunar and 3 more martian lithologies, and mesosiderite classes A, B and C.
  - Ungrouped and unassigned nodes (C-ung, Chondrite-ung, Achondrite-prim-ung, Achondrite-ung, Iron ungrouped, Pallasite ungrouped).
- Two divisions are added. **Achondrites (unassigned)** holds MetBull's `Achondrite-ung`, which does not separate primitive from differentiated. **Unclassified meteorites** holds catch-alls with no petrologic lineage (`Stone-uncl`, `Stony iron`, `Impact melt breccia`, `Fusion crust`, `Relict meteorite`, `Unknown`).
- Non-meteorite labels (`Pseudometeorite`, `Terrestrial rock`, `Impact Crater`, `Discredited`, `Doubtful …`) are excluded from the tree but kept in the crosswalk.

## Verification

- Official records in source: **79,825**
- Official records mapped to tree: **79,825**
- Official records excluded (non-meteorite statuses): **0**
- Difference (should be 0): **0**
- Distinct MetBull classifications: **592**
- Unmapped classifications (should be 0): **0**
- Independent regex counts over the CSV match the tree for H (30,201), Lunar (820) and the IAB complex (396).

## Open points

- **IIICD:** MetBull has no records with this label. Former IIICD irons are filed within the IAB-complex subgroups (Wasson & Kallemeyn 2002). The row is kept with a note.
- **Pyroxene pallasite:** MetBull has no records with this label. These are filed as `Pallasite, ungrouped`. The row is kept with a note.
- **Duplicated `IICD` in the baseline:** read as IIICD in the WIN-IAB clan and a missing IIC among the irons. Confirm this reading.

## Change log

| Change | Location | Baseline value | New value | Reason |
|---|---|---|---|---|
| Corrected | Contents!A1 | Weisberg et al (2005) | Weisberg et al. (2006) | Title year matched to the citation. |
| Corrected | Clan | WIN-IAB-IICD | WIN-IAB-IIICD | Weisberg et al. (2006) groups winonaites with IAB and IIICD irons. |
| Corrected | Primitive Achondrites > WIN-IAB-IIICD | IICD | IIICD | IICD is not a defined iron group; IIICD intended. |
| Removed | Differentiated Achondrites > Iron | IICD | (removed) | Duplicate of the IICD/IIICD typo; IIICD sits in WIN-IAB-IIICD. IIC added in its place. |
| Added | Differentiated Achondrites > Iron |  | IIC | Weisberg et al. (2006) iron group missing from baseline; present in MetBull. |
| Added | Differentiated Achondrites > Iron |  | IIF | Weisberg et al. (2006) iron group missing from baseline; present in MetBull. |
| Corrected | Chondrites > Carbonaceous > CR > CB | CB a / CB b | CBa / CBb | Normalised to Weisberg and MetBull spelling. |
| Corrected | Chondrites > Carbonaceous > CV-CK > CV | CV a / CV b / CV reduced | CVoxA / CVoxB / CVred | Normalised to Weisberg and MetBull subgroup labels. |
| Restructured | ClassificationSystem | Merged cells A:B and D:E | Unmerged; blank cells for unused ranks | Merged cells break filtering and sorting. |
| Added | ClassificationSystem |  | Columns F-L | MetBull label, source, live record counts, notes, tree path. |
| Added | ClassificationSystem |  | 66 MetBull extension nodes | Green rows. Groups and subgroups from MetBull, plus unassigned and ungrouped nodes so every MetBull classification maps to a node. |
| Added | Divisions |  | Achondrites (unassigned); Unclassified meteorites | MetBull 'Achondrite-ung' does not separate primitive from differentiated; catch-all classes (Stone-uncl, Unknown, etc.) have no petrologic lineage. |
| Added | Sheets |  | MetBullCrosswalk, PetrologicTypes, Qualifiers, ChangeLog | See Contents. |

## Node notes

Tree nodes that carry a note (source: `ClassificationSystem`, column K).

| Tree path | MetBull label | Source | Note |
|---|---|---|---|
| Chondrites | Chondrite | MetBull extension | Division-level node for MetBull 'Chondrite-uncl' (insufficiently studied) and 'Chondrite-fusion crust'. |
| Chondrites > Carbonaceous | C | MetBull extension | Class-level node for MetBull 'C', 'C2', 'C3' etc. (carbonaceous, group not assigned). |
| Chondrites > Carbonaceous > CR |  | MetBull extension | Clan-level node for MetBull 'CH/CBb' (transitional, Isheyevo). |
| Chondrites > Carbonaceous > CR > CB > CBa | CBa | Weisberg et al. 2006 (corrected) | Baseline label 'CB a' normalised to Weisberg/MetBull 'CBa'. |
| Chondrites > Carbonaceous > CR > CB > CBb | CBb | Weisberg et al. 2006 (corrected) | Baseline label 'CB b' normalised to Weisberg/MetBull 'CBb'. |
| Chondrites > Carbonaceous > CV-CK > CV > CVox | CVox | MetBull extension | Oxidized CV, not assigned to the Allende-like or Bali-like subgroup. |
| Chondrites > Carbonaceous > CV-CK > CV > CVoxA | CVoxA | Weisberg et al. 2006 (corrected) | Baseline label 'CV a' normalised to Weisberg/MetBull 'CVoxA' (oxidized, Allende-like). |
| Chondrites > Carbonaceous > CV-CK > CV > CVoxB | CVoxB | Weisberg et al. 2006 (corrected) | Baseline label 'CV b' normalised to Weisberg/MetBull 'CVoxB' (oxidized, Bali-like). |
| Chondrites > Carbonaceous > CV-CK > CV > CVred | CVred | Weisberg et al. 2006 (corrected) | Baseline label 'CV reduced' normalised to Weisberg/MetBull 'CVred'. |
| Chondrites > Carbonaceous > CL | CL | MetBull extension | Loongana-type (CL) carbonaceous chondrites (Metzler et al. 2021); clan not assigned. |
| Chondrites > Carbonaceous > C-ung | C-ung | MetBull extension | Ungrouped carbonaceous chondrites (MetBull 'C-ung', 'C2-ung', 'C3-ung' etc.). |
| Chondrites > Enstatite > EH-EL | E | MetBull extension | Clan-level node for MetBull 'E', 'E3' etc. (enstatite chondrite, EH/EL not assigned). |
| Chondrites > Ordinary > H-L-LL | OC | MetBull extension | Clan-level node for MetBull 'OC', 'OC3' etc. (ordinary chondrite, group not assigned). |
| Chondrites > Ordinary > H-L-LL > H/L | H/L | MetBull extension | Intermediate between H and L (MetBull 'H/L3', 'H/L4' etc.). |
| Chondrites > Ordinary > H-L-LL > L/LL | L/LL | MetBull extension | Intermediate between L and LL (MetBull 'L/LL3', 'L/LL5' etc.). |
| Chondrites > Chondrite-ung | Chondrite-ung | MetBull extension | Ungrouped chondrites (MetBull 'Chondrite-ung'). |
| Primitive Achondrites | Achondrite-prim | MetBull extension | Division-level node for MetBull 'Achondrite-prim' (primitive achondrite, group not assigned). |
| Primitive Achondrites > ACA-LOD | Acapulcoite/lodranite | MetBull extension | Clan-level node for MetBull 'Acapulcoite/lodranite' (transitional). |
| Primitive Achondrites > Brachinite > Brachinite-like | Achondrite (brachinite-like) | MetBull extension | MetBull 'Achondrite (brachinite-like)'; brachinite affinity, not formally assigned. |
| Primitive Achondrites > WIN-IAB-IIICD > Winonaite | Winonaite | Weisberg et al. 2006 (corrected) | Clan label 'WIN-IAB-IICD' corrected to 'WIN-IAB-IIICD'. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB | Iron, IAB complex | Weisberg et al. 2006 (corrected) | MetBull files IAB irons as 'Iron, IAB complex' and subgroups (Wasson & Kallemeyn 2002). Clan label corrected. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-MG | Iron, IAB-MG | MetBull extension | IAB main group. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLL | Iron, IAB-sLL | MetBull extension | IAB subgroup: low Au, low Ni. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLM | Iron, IAB-sLM | MetBull extension | IAB subgroup: low Au, medium Ni. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sLH | Iron, IAB-sLH | MetBull extension | IAB subgroup: low Au, high Ni. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sHL | Iron, IAB-sHL | MetBull extension | IAB subgroup: high Au, low Ni. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-sHH | Iron, IAB-sHH | MetBull extension | IAB subgroup: high Au, high Ni. |
| Primitive Achondrites > WIN-IAB-IIICD > IAB > IAB-ung | Iron, IAB-ung | MetBull extension | IAB-complex irons not assigned to a subgroup. |
| Primitive Achondrites > WIN-IAB-IIICD > IIICD |  | Weisberg et al. 2006 (corrected) | Baseline 'IICD' corrected to 'IIICD'. No MetBull label: MetBull files former IIICD irons within the IAB complex subgroups (Wasson & Kallemeyn 2002). |
| Primitive Achondrites > Enstatite achondrite | Enst achon | MetBull extension | MetBull 'Enst achon' / 'Enst achon-ung': non-aubrite enstatite achondrites, mostly primitive (partial-melt residues). |
| Primitive Achondrites > Achondrite-prim-ung | Achondrite-prim-ung | MetBull extension | Ungrouped primitive achondrites (MetBull 'Achondrite-prim-ung'). |
| Differentiated Achondrites > Iron | Iron | MetBull extension | Clan-level node for MetBull 'Iron' (iron, group not assigned). |
| Differentiated Achondrites > Iron > IIC | Iron, IIC | Weisberg et al. 2006 (corrected) | Added: Weisberg et al. (2006) iron group missing from baseline (baseline listed 'IICD' here). |
| Differentiated Achondrites > Iron > IIF | Iron, IIF | Weisberg et al. 2006 (corrected) | Added: Weisberg et al. (2006) iron group missing from baseline. |
| Differentiated Achondrites > Iron > IIG | Iron, IIG | MetBull extension | Defined after Weisberg et al. (2006) (Wasson & Choe 2009). |
| Differentiated Achondrites > Martian | Martian | MetBull extension | Clan-level node for MetBull 'Martian' (lithology not assigned). |
| Differentiated Achondrites > Martian > Polymict breccia | Martian (polymict breccia) | MetBull extension | NWA 7034 and pairs. |
| Differentiated Achondrites > Martian > Augite basalt | Martian (augite basalt) | MetBull extension | NWA 8159. |
| Differentiated Achondrites > Martian > Vesicular basalt | Martian (vesicular basalt) | MetBull extension | NWA 16272. |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-A | Mesosiderite-A | MetBull extension | Silicate class A (basaltic + orthopyroxenite); digit 1-4 = metamorphic grade. |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-B | Mesosiderite-B | MetBull extension | Silicate class B (orthopyroxenite-rich); digit 1-4 = metamorphic grade. |
| Differentiated Achondrites > Mesosiderite > Mesosiderite-C | Mesosiderite-C | MetBull extension | Silicate class C (orthopyroxenite-dominated); digit 1-4 = metamorphic grade. |
| Differentiated Achondrites > Pallasite | Pallasite | MetBull extension | Clan-level node for MetBull 'Pallasite' (group not assigned). |
| Differentiated Achondrites > Pallasite > Pyroxene Pallasite |  | Weisberg et al. 2006 | No MetBull label: pyroxene pallasites are filed as 'Pallasite, ungrouped'. |
| Achondrites (unassigned) |  | MetBull extension | New division: achondrites whose differentiation stage is not assigned in MetBull. |
| Achondrites (unassigned) > Achondrite-ung | Achondrite-ung | MetBull extension | Ungrouped achondrites (MetBull 'Achondrite-ung'); MetBull does not split primitive vs differentiated. |
| Unclassified meteorites |  | MetBull extension | New division: MetBull classifications with no petrologic lineage. |
| Unclassified meteorites > Stony iron | Stony iron | MetBull extension | Meridiani Planum 002-005 (found on Mars). |
| Unclassified meteorites > Fusion crust | Fusion crust | MetBull extension | Fusion-crust fragment only. |
| Unclassified meteorites > Relict meteorite | Relict meteorite | MetBull extension | Fossil meteorite, original class not determinable. |
| Unclassified meteorites > Unknown | Unknown | MetBull extension | Placeholder used mainly for Provisional names awaiting classification. |

## Qualifiers

| Qualifier | MetBull form | Meaning | Official records |
|---|---|---|---|
| an | `-an` | Anomalous: assigned to the group but with unusual properties. | 237 |
| ung | `-ung` | Ungrouped: not a member of any defined group. C/Chondrite/Achondrite/Achondrite-prim -ung map to dedicated ungrouped nodes; elsewhere kept as a qualifier. | 9 |
| uncl | `-uncl` | Unclassified: not studied sufficiently to assign a group. | 0 |
| melt breccia | `-melt breccia` | Impact-melt breccia lithology. | 634 |
| melt rock | `-melt rock` | Impact-melt rock (totally melted). | 142 |
| imp melt | `-imp melt` | Impact melt. | 54 |
| metal | `-metal` | Metal-rich fragment of the group. | 13 |
| pmict | `-pmict` | Polymict breccia. | 483 |
| mmict | `-mmict` | Monomict breccia. | 309 |
| pm | `-pm` | Polymict (diogenite usage). | 76 |
| br | `-br` | Brecciated. | 273 |
| unbr | `-unbr` | Unbrecciated. | 154 |
| fusion crust | `-fusion crust` | Fusion-crust fragment only. | 0 |
| relict | `Relict ...` | Relict (fossil) meteorite, largely replaced by terrestrial minerals. | 0 |
| affinity:L | `H(L), LL(L)` | Between groups; first-named group preferred, affinity to L. | 36 |
| affinity:LL | `L(LL)` | Between groups; L preferred, affinity to LL. | 27 |
| affinity:H | `L(H)` | Between groups; L preferred, affinity to H. | 4 |
| uncertain (?) | `?, (?), (5?)` | Uncertain assignment of group or type. Recorded in the 'Uncertain (?)' column, not as a qualifier. | 24 |

## Petrologic type notation

| Notation | Example | Meaning | Official records |
|---|---|---|---|
| single | `H5` | One petrologic type. | 66,029 |
| subtype | `LL3.05, CO3.1` | Type 3 subtype (3.00-3.9) for unequilibrated chondrites. | 1,279 |
| range | `H3-6, L(LL)3.5-3.7` | Spread of types: breccia of several types, or uncertainty range for subtypes. | 1,292 |
| intermediate | `H4/5, C1/2-ung` | Intermediate between two types (not resolved). | 1,171 |
| approximate | `L~5, H/L~4` | Type estimated, usually from limited data (~). | 873 |
| upper bound | `LL<3.5` | Type below the stated value. | 1 |
