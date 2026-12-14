# Wikidata equivalences for the meteorite classification tree

Checked against live Wikidata on 2026-10-18. All 81 QIDs used (primary and related) were re-fetched and resolve, with no redirects.

## Method

1. SPARQL sweep of every item that is a transitive subclass of *meteorite* (Q60186): 56 items.
2. Label searches in English, German and French for each node, plus full-text search, to catch items that have no subclass-of statement. This found four group items the sweep missed: IIICD meteorite (Q14565709), Pallasite main group (Q7127751), Pyroxene pallasite grouplet (Q7263730) and Eagle Station grouplet (Q5325263).
3. Each match was assigned by hand as a SKOS predicate; nothing was matched on label string alone.

## Result

| Match | Nodes |
|---|---|
| skos:exactMatch | 45 |
| skos:closeMatch | 3 |
| skos:relatedMatch (flagged for review) | 1 |
| no Wikidata item | 69 |

Nodes with a match hold 94.9% of official MetBull records (75,703 of 79,760), because Wikidata covers the big groups (H, L, LL, CM, CK, eucrites, diogenites, howardites, ureilites) and misses mainly subgroups, clans and ungrouped bins.

## Decisions to check

- **CO (relatedMatch, review).** Q7103521 mixes two things: its English label and enwiki article are the Ornans meteorite, while its German label and dewiki article are the CO chondrite group. There is no clean CO group item. The separate Ornans meteorite item (Q4045987) is recorded as the type specimen.
- **Clans with the same membership as a class** (EH-EL, H-L-LL) and the single-group CI clan use closeMatch to the class or group item, so exactMatch stays one-to-one.
- **Differentiated Achondrites has no match.** Wikidata's *achondrite* also contains the primitive achondrites, and *asteroidal achondrite* leaves out lunar and martian meteorites; neither holds the irons. Both are recorded as `overlap`.
- **CB chondrite** has a probable duplicate, Q816732 ("Bencubbinit", dewiki only), recorded as `possible_duplicate`.
- **Lunar subgroups** link only to the generic rock type (anorthosite, basalt, breccia, impactite, etc.) under relation `lithology`. These are not equivalences and carry no `wikidata_qid`.
- **Martian orthopyroxenite, polymict breccia and augite basalt** each consist of one meteorite (ALH 84001, NWA 7034, NWA 8159); those meteorite items are recorded as `sole_member`, not as matches.

## Groups worth creating in Wikidata

The largest unmatched nodes by official record count: L/LL, EH, EL, CVred, IIIAB, IAB-MG, ungrouped iron, lunar feldspathic breccia and ungrouped achondrite. Iron groups IC, IID, IIF, IIIE, IIIF and IVA, and the CO, CH and CL chondrite groups, also have no items.
