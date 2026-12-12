# Dataset registry

4 dataset(s). Generated from `registry.json`; do not edit.

| Dataset | Current version | Latest release | Modified | Versions |
|---|---|---|---|---|
| [Dana Classification (8th edition)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/dana-classification/datapackage.json) (`dana-classification`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/dana-classification/2026-12-11) | 2026-12-11T14:47:44Z | 1 |
| [Mineral Names](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/mineral-names/datapackage.json) (`mineral-names`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/mineral-names/2026-12-11) | 2026-12-11T14:47:44Z | 1 |
| [Rock Classifications](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/rock-classifications/datapackage.json) (`rock-classifications`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/rock-classifications/2026-12-11) | 2026-12-11T23:23:55Z | 1 |
| [Nickel-Strunz Classification (10th edition, MinDat)](https://github.com/ben-norton/geospecimens-dataset-registry/blob/main/datasets/strunz-classification/datapackage.json) (`strunz-classification`) | 2026-12-11 | [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/strunz-classification/2026-12-11) | 2026-12-11T14:47:44Z | 1 |

## Dana Classification (8th edition) (`dana-classification`)

Hierarchy of the New Dana mineral classification, 8th edition: classes, subclasses, groups and species with their Dana numbers and ideal formulas. Shared classification structure: base columns id, code, rank, label, parent_id, parent_code, depth, path, mineral_name_uri, followed by scheme-specific extension columns. The hierarchy is a recursive self join parent_id -> id; path gives the materialized root-to-node path for subtree queries without recursion.

**Cite:** Norton, B. (2026). Dana Classification (8th edition) (version 2026-12-11) [Data set]. geospecimens.org. https://github.com/geospecimens/geospecimens-dataset-registry

| Version | Status | Modified | Release | data.csv sha256 |
|---|---|---|---|---|
| [2026-12-11](https://github.com/ben-norton/geospecimens-dataset-registry/tree/dana-classification/2026-12-11/datasets/dana-classification) | current | 2026-12-11T14:47:44Z | [release](https://github.com/ben-norton/geospecimens-dataset-registry/releases/tag/dana-classification/2026-12-11) | `bc668784b4f0…` |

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
