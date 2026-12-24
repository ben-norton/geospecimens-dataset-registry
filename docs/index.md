# Dataset registry

13 dataset(s). Generated from `registry.json`; do not edit.

| Dataset | Current version | Latest release | Modified | Versions |
|---|---|---|---|---|
| [Dana Classification (8th edition)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/dana-classification/datapackage.json) (`dana-classification`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/dana-classification/2026-12-11) | 2026-12-11T14:47:44Z | 1 |
| [GADM 4.1 Administrative Areas](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/gadm/datapackage.json) (`gadm`) | 2026-12-24 | [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/gadm/2026-12-24) | 2026-12-24T22:09:06Z | 1 |
| [Geologic Timescales](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/geologic-timescales/datapackage.json) (`geologic-timescales`) | 2026-12-16 | [2026-12-16](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geologic-timescales/2026-12-16) | 2026-12-16T16:38:02Z | 1 |
| [Geopolitical Units](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/geopolitical/datapackage.json) (`geopolitical`) | 2026-12-16 | [2026-12-16](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geopolitical/2026-12-16) | 2026-12-16T16:38:03Z | 1 |
| [GeoSpecimens SKOS Vocabularies](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/geospecimens-vocabularies/datapackage.json) (`geospecimens-vocabularies`) | 2026-12-24 | [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geospecimens-vocabularies/2026-12-24) | 2026-12-24T22:08:29Z | 1 |
| [Lithostratigraphic Map of Switzerland (GK500)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/gk500/datapackage.json) (`gk500`) | 2026-12-14 | [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/gk500/2026-12-14) | 2026-12-14T19:25:37Z | 1 |
| [Meteorite Classifications (Weisberg et al. 2006, extended with the Meteoritical Bulletin)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/meteorite-classifications/datapackage.json) (`meteorite-classifications`) | 2026-12-14 | [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/meteorite-classifications/2026-12-14) | 2026-12-14T18:59:47Z | 1 |
| [Meteoritical Bulletin Database](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/metsocbulletin/datapackage.json) (`metsocbulletin`) | 2026-12-24 | [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/metsocbulletin/2026-12-24) | 2026-12-24T22:08:30Z | 1 |
| [Mineral Names](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/mineral-names/datapackage.json) (`mineral-names`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/mineral-names/2026-12-11) | 2026-12-11T14:47:44Z | 1 |
| [Rock Classifications](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/rock-classifications/datapackage.json) (`rock-classifications`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/rock-classifications/2026-12-11) | 2026-12-11T23:23:55Z | 1 |
| [Nickel-Strunz Classification (10th edition, MinDat)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/strunz-classification/datapackage.json) (`strunz-classification`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/strunz-classification/2026-12-11) | 2026-12-11T14:47:44Z | 1 |
| [Tectonic Map of Switzerland (TK500)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/tk500/datapackage.json) (`tk500`) | 2026-12-14 | [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/tk500/2026-12-14) | 2026-12-14T19:25:37Z | 1 |
| [World Countries (ISO 3166-1, 37 languages)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/world-countries/datapackage.json) (`world-countries`) | 2026-12-24 | [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/world-countries/2026-12-24) | 2026-12-24T22:08:29Z | 1 |

## Dana Classification (8th edition) (`dana-classification`)

Hierarchy of the New Dana mineral classification, 8th edition: classes, subclasses, groups and species with their Dana numbers and ideal formulas. Shared classification structure: base columns id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri, followed by scheme-specific extension columns. The hierarchy is a recursive self join parent_id -> id; path gives the materialized root-to-node path for subtree queries without recursion.

**Cite:** Norton, B. (2026). Dana Classification (8th edition) (version 2026-12-11) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/tree/dana-classification/2026-12-11/datasets/dana-classification) | current | 2026-12-11T14:47:44Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/dana-classification/2026-12-11) | `bc668784b4f0…` |

## GADM 4.1 Administrative Areas (`gadm`)

Administrative units of the Database of Global Administrative Areas (GADM), version 4.1, in one table linked by parent_id: 263 countries (level 0), 3,660 first-order divisions (level 1, with their local and English type, ISO 3166-2 code and alternate names), 47,216 second-order (level 2) and 144,192 third-order divisions (level 3). Filter on `level` to work with one level; follow parent_id upwards for the containing unit. The attribute table only: no geometry. Built from the four per-level exports of the GADM 4.1 geopackage made for the Swiss Geological Collections Portal pipeline. GADM allows academic and other non-commercial use only and no redistribution without permission: data.csv and the exports in sources/ are tracked with DVC and are not in the git repository or any release.

**Cite:** Norton, B. (2026). GADM 4.1 Administrative Areas (version 2026-12-24) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Source data: GADM (https://gadm.org).

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/tree/gadm/2026-12-24/datasets/gadm) | current | 2026-12-24T22:09:06Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/gadm/2026-12-24) | `ea0b6b613109…` |

## Geologic Timescales (`geologic-timescales`)

Geologic time intervals of 119 international, regional, biostratigraphic, magnetostratigraphic, land-mammal-age and planetary timescales, aggregated by the GeoSpecimens registry. One row per interval per timescale (3,977 rows, 2,735 distinct intervals): labels in English, German, French and Italian; rank; start and end ages in Ma with the source's verbatim values and uncertainties; duration; chart colours; and, for the timescale the interval belongs to, its title, citation, publisher, spatial coverage, version and license. Sources include the International Commission on Stratigraphy chart, Geologic Time Scale 2020 (via the Paleobiology Database), Macrostrat, DeepTimeKB regional standards, GeoWhen, the geomagnetic polarity timescale of Gee & Kent (2007) and planetary timescales. Not a hierarchy: intervals carry no parent link in this version.

**Cite:** Norton, B. (2026). Geologic Timescales (version 2026-12-16) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Compiled from the International Commission on Stratigraphy, Paleobiology Database, Macrostrat, DeepTimeKB, GeoWhen and PaleoEarthLabs; see the citation and license columns for each timescale.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-16](https://github.com/ben-norton/geospecimens-dataset-registry/tree/geologic-timescales/2026-12-16/datasets/geologic-timescales) | current | 2026-12-16T16:38:02Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geologic-timescales/2026-12-16) | `c1c70cc768c1…` |

## Geopolitical Units (`geopolitical`)

Countries and their administrative divisions as recorded in the GeoSpecimens registry, in one table linked by parent_id: 249 ISO 3166-1 countries and territories (ISO English short name, United States Board on Geographic Names conventional name, alpha-2 and alpha-3 codes), 4,892 first-order divisions (states, provinces, regions, cantons... with their country-specific type) for 204 of them, and 3,221 second-order divisions (counties, parishes, municipios, independent cities...) for the United States and its outlying areas. Filter on `level` to work with one level; follow parent_id upwards for the containing unit. Intended as the reference list for the country and state/province fields of specimen records.

**Cite:** Norton, B. (2026). Geopolitical Units (version 2026-12-16) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-16](https://github.com/ben-norton/geospecimens-dataset-registry/tree/geopolitical/2026-12-16/datasets/geopolitical) | current | 2026-12-16T16:38:03Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geopolitical/2026-12-16) | `1c01d3a14966…` |

## GeoSpecimens SKOS Vocabularies (`geospecimens-vocabularies`)

The concepts of the 7 SKOS concept schemes published by GeoSpecimens at kos.geospecimens.org that the Swiss Geological Collections Portal import schema binds columns and assertion values to, in one table of 104 concepts: Aggregate Form (26); Geological Material Assertion Types (17); Geological Specimen Material Category (16); Geological Specimen Name Type (19); Hazard Types (6); Luster (12); Specimen Part Proportion (8). One row per concept with its labels, notation, definition, notes, sources, registration status, hierarchical and mapping relations (IRIs, pipe-separated); filter on `vocabulary` to work with one scheme. Vocabulary versions as published on 2026-12-14. The vocabularies themselves are maintained on kos.geospecimens.org (Turtle, JSON-LD, CSV); this package is their tabular snapshot for reconciliation.

**Cite:** Norton, B. (2026). GeoSpecimens SKOS Vocabularies (version 2026-12-24) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Vocabularies by GeoSpecimens, CC BY 4.0; the Geological Material Assertion Types were developed by the TDWG Mineralogy Extension Task Group.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/tree/geospecimens-vocabularies/2026-12-24/datasets/geospecimens-vocabularies) | current | 2026-12-24T22:08:29Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/geospecimens-vocabularies/2026-12-24) | `fcb4389ab364…` |

## Lithostratigraphic Map of Switzerland (GK500) (`gk500`)

Attribute table of the Geological Map of Switzerland 1:500 000 (GK500, swisstopo) for Switzerland and neighbouring regions, one row per map polygon (23,216 rows, no geometry). Each polygon carries its GK500 legend unit (138 lithostratigraphic, chronostratigraphic and lithological units), its age (period, epoch, stage), its tectonic position (domain, subdomain, unit) and the lithological attributes of the Lithological Map of Switzerland 1:500 000 (petrography, lithological group, main rock group), which reuses the GK500 (2005) polygons and attributes them from the Lithological-petrographic Map 1:200 000 (2nd edition, 1963-1967). All values are in German; some columns write umlauts as ae/oe/ue. To work with map units rather than polygons, group by formation_name. Transformed from the GeoSpecimens registry export gk500_lithostratigraphy.csv. Source data: Federal Office of Topography swisstopo.

**Cite:** Norton, B. (2026). Lithostratigraphic Map of Switzerland (GK500) (version 2026-12-14) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Source data: Federal Office of Topography swisstopo.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/tree/gk500/2026-12-14/datasets/gk500) | current | 2026-12-14T19:25:37Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/gk500/2026-12-14) | `a0c7ae41bf26…` |

## Meteorite Classifications (Weisberg et al. 2006, extended with the Meteoritical Bulletin) (`meteorite-classifications`)

Hierarchical classification of meteorites: Weisberg, McCoy & Krot (2006) as the foundation, extended to finer levels with the Meteoritical Bulletin Database (MetBull). 118 nodes over the ranks division > class > clan > group > subgroup (70 from Weisberg et al. 2006, 48 MetBull extensions such as subgroups, lunar lithologies, post-2006 groups, ungrouped bins and intermediates). Each node has a description, its source, its MetBull label, MetBull record counts and a hand-checked SKOS mapping to Wikidata. Petrologic type (H5, CO3.05) and qualifiers (-an, -melt breccia) are facets of a MetBull classification, not ranks, so H5 and H4/5 both belong to the H node. Shared classification structure: base columns id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri, followed by scheme-specific extension columns. The hierarchy is a recursive self join parent_id -> id; path gives the materialized root-to-node path for subtree queries without recursion.

**Cite:** Norton, B. (2026). Meteorite Classifications (Weisberg et al. 2006, extended with the Meteoritical Bulletin) (version 2026-12-14) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/tree/meteorite-classifications/2026-12-14/datasets/meteorite-classifications) | current | 2026-12-14T18:59:47Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/meteorite-classifications/2026-12-14) | `7f9806233db7…` |

## Meteoritical Bulletin Database (`metsocbulletin`)

Every entry of the Meteoritical Bulletin Database of the Meteoritical Society as exported on 2026-09-10: 86,885 named meteorites and other entries (Official 79,825, Provisional 6,185, Pseudo 299, Doubtful 193, Crater 190, Relict 99), with the record header (name, status, abbreviation, fall or find, years, country, mass, alternate names, the recommended classification and up to five classifications with their sources, the geography section) and the fields of the published write-up (mass, pieces, class, mineral compositions, classifier, type specimen, weathering and shock stage, ...). One row per Database record; the row key is the Database's record number. The Database's text is kept as scraped: numbers and dates are text columns. 1,421 entries are observed falls. The Meteoritical Society states no redistribution license for the Database: data.csv is tracked with DVC and is not in the git repository or any release.

**Cite:** Norton, B. (2026). Meteoritical Bulletin Database (version 2026-12-24) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Source data: The Meteoritical Society, Meteoritical Bulletin Database.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/tree/metsocbulletin/2026-12-24/datasets/metsocbulletin) | current | 2026-12-24T22:08:30Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/metsocbulletin/2026-12-24) | `252600a13208…` |

## Mineral Names (`mineral-names`)

Mineral names held by the GeoSpecimens registry: species, varieties, groups and series, with English, German and French labels, name types from the Geological Specimen Name Type vocabulary, IMA status, Dana / Strunz / Hey's numbers, chemistry and type-locality country. One row per name record; not a hierarchy (parent_id is a registry-internal id and is not resolvable within the file).

**Cite:** Norton, B. (2026). Mineral Names (version 2026-12-11) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/tree/mineral-names/2026-12-11/datasets/mineral-names) | current | 2026-12-11T14:47:44Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/mineral-names/2026-12-11) | `89a5a271e3e4…` |

## Rock Classifications (`rock-classifications`)

Rock names from four classification schemes held by the GeoSpecimens registry: the BGS Rock Classification Scheme (version 3), the Mindat rock classification, the IUGS metamorphic rock classification and glossary (Fettes & Desmons 2011) and the USGS volcanic materials science language (2004). Each entry has its English name, German, French and Italian labels with their provenance, the BGS code and entry type where the scheme has them, a definition, and a link to the source entry. Prepared for the Swiss Geological Collections Portal. One row per entry; a flat table, not a hierarchy: the same name can appear once per scheme.

**Cite:** Norton, B. (2026). Rock Classifications (version 2026-12-11) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/tree/rock-classifications/2026-12-11/datasets/rock-classifications) | current | 2026-12-11T23:23:55Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/rock-classifications/2026-12-11) | `6d08a342044b…` |

## Nickel-Strunz Classification (10th edition, MinDat) (`strunz-classification`)

Hierarchy of the Nickel-Strunz mineral classification, 10th edition as maintained by MinDat: classes, divisions, families, groups and species with their Strunz numbers and MinDat links. Shared classification structure: base columns id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri, followed by scheme-specific extension columns. The hierarchy is a recursive self join parent_id -> id; path gives the materialized root-to-node path for subtree queries without recursion.

**Cite:** Norton, B. (2026). Nickel-Strunz Classification (10th edition, MinDat) (version 2026-12-11) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/tree/strunz-classification/2026-12-11/datasets/strunz-classification) | current | 2026-12-11T14:47:44Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/strunz-classification/2026-12-11) | `b543db3dd24f…` |

## Tectonic Map of Switzerland (TK500) (`tk500`)

Attribute table of the Tectonic Map of Switzerland 1:500 000 (TK500, 4th edition, 2024, swisstopo) for Switzerland and neighbouring regions, one row per map polygon (1,555 rows, no geometry). Each polygon carries its place in the tectonic hierarchy (domain > subdomain > unit > subunit), its TK500 legend code (122 codes), its paleogeographic origin, lithology, age and rock type, and its perimeter and area. Tectonic units group rocks with a common geodynamic history and are separated from one another by tectonic discontinuities; units are grouped into structural domains separated by major discontinuities. The explanatory notes (documentation_url) define each unit. Values are in English. To work with map units rather than polygons, group by tk_id or by the unit columns. Transformed from the GeoSpecimens registry export tk500_tectonic_units.csv. Source data: Federal Office of Topography swisstopo.

**Cite:** Norton, B. (2026). Tectonic Map of Switzerland (TK500) (version 2026-12-14) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Source data: Federal Office of Topography swisstopo.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-14](https://github.com/ben-norton/geospecimens-dataset-registry/tree/tk500/2026-12-14/datasets/tk500) | current | 2026-12-14T19:25:37Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/tk500/2026-12-14) | `011e2564395c…` |

## World Countries (ISO 3166-1, 37 languages) (`world-countries`)

The 249 countries, territories and areas of geographical interest that have an officially assigned ISO 3166-1 code, with their numeric, alpha-2 and alpha-3 codes and their short name in 37 languages (Arabic, Bulgarian, Breton, Czech, Danish, German, Greek, English, Esperanto, Spanish, Estonian, Basque, Persian, Finnish, French, Croatian, Hungarian, Armenian, Italian, Japanese, Korean, Lithuanian, Dutch, Norwegian, Polish, Portuguese, Romanian, Russian, Slovak, Slovenian, Serbian, Swedish, Thai, Turkish, Ukrainian, Simplified and Traditional Chinese), one column per language. From the world_countries project of Stefan Gabos (MIT). Intended for resolving a country name written in any of these languages to its ISO codes and English name, as a complement to the geopolitical dataset, which carries English names only.

**Cite:** Norton, B. (2026). World Countries (ISO 3166-1, 37 languages) (version 2026-12-24) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry. Source data: world_countries by Stefan Gabos, MIT.

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-24](https://github.com/ben-norton/geospecimens-dataset-registry/tree/world-countries/2026-12-24/datasets/world-countries) | current | 2026-12-24T22:08:29Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/world-countries/2026-12-24) | `5b477151f03b…` |
