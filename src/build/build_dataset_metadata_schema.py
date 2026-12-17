#!/usr/bin/env python3
"""
Generate the dataset metadata schema for the collections-portal authoritative
dataset registry, aligned to W3C DCAT 3 (Recommendation, 22 Aug 2024).

Outputs (to ../../schemas/dcat/ relative to this script):
  dataset_metadata_schema.csv        field dictionary, one row per field (incl. nested)
  dataset_metadata_schema.json       JSON Schema (draft 2020-12) for a registry record
  dataset_metadata_context.jsonld    JSON-LD context mapping field names -> DCAT IRIs

The two primary files are produced from the single FIELDS list below.
"""
import csv, json, os
from collections import OrderedDict

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "schemas", "dcat")
os.makedirs(OUT, exist_ok=True)

SCHEMA_VERSION = "1.0.0"
SCHEMA_ID = "https://geospecimens.org/schemas/ch-portal/dataset-registry/dataset_metadata_schema.json"
REGISTRY_NS = "https://geospecimens.org/ns/registry#"

NS = {
    "dcat":  "http://www.w3.org/ns/dcat#",
    "dct":   "http://purl.org/dc/terms/",
    "foaf":  "http://xmlns.com/foaf/0.1/",
    "vcard": "http://www.w3.org/2006/vcard/ns#",
    "prov":  "http://www.w3.org/ns/prov#",
    "adms":  "http://www.w3.org/ns/adms#",
    "spdx":  "http://spdx.org/rdf/terms#",
    "locn":  "http://www.w3.org/ns/locn#",
    "skos":  "http://www.w3.org/2004/02/skos/core#",
    "rdfs":  "http://www.w3.org/2000/01/rdf-schema#",
    "xsd":   "http://www.w3.org/2001/XMLSchema#",
    "reg":   REGISTRY_NS,
}

def iri(curie):
    if not curie or ":" not in curie:
        return ""
    p, l = curie.split(":", 1)
    return NS[p] + l if p in NS else curie

# Controlled vocabularies referenced by fields --------------------------------
VOCAB = {
    "eu_data_theme":   "EU Data Theme authority table — http://publications.europa.eu/resource/authority/data-theme",
    "eu_access_right": "EU Access Right authority table — http://publications.europa.eu/resource/authority/access-right (PUBLIC | RESTRICTED | NON_PUBLIC)",
    "eu_frequency":    "EU Frequency authority table — http://publications.europa.eu/resource/authority/frequency",
    "eu_file_type":    "EU File Type authority table — http://publications.europa.eu/resource/authority/file-type",
    "eu_dataset_status": "EU Dataset Status authority table — http://publications.europa.eu/resource/authority/dataset-status (COMPLETED | DEVELOP | DEPRECATED | WITHDRAWN)",
    "iana_media_type": "IANA Media Types registry — https://www.iana.org/assignments/media-types",
    "bcp47":           "IETF BCP 47 language tag (Swiss portal: de, fr, it, rm, en)",
    "cc_license":      "Creative Commons license IRIs (CC0-1.0, CC-BY-4.0, CC-BY-NC-4.0) — https://creativecommons.org/ ; SPDX identifier in parentheses",
    "dataset_type":    "reg:DatasetType — occurrence | checklist | sampling-event | metadata-only (aligned to GBIF dataset types)",
    "agent_type":      "foaf:Organization | foaf:Person",
    "role":            "ISO 19115 CI_RoleCode (http://def.isotc211.org/iso19115/-1/2014/CommonClasses/code/CI_RoleCode/) e.g. custodian, owner, originator, distributor, pointOfContact",
    "relation_role":   "reg:RelationRole — collection | institution | source | derived | supplement | related (registry-defined roles for dcat:hadRole)",
    "checksum_algo":   "SPDX checksum algorithms — spdx:checksumAlgorithm_sha256 | _sha1 | _md5",
    "geonames_swisstopo": "GeoNames IRI (https://sws.geonames.org/) or swisstopo administrative unit; Switzerland = https://sws.geonames.org/2658434/",
    "wkt":             "WKT literal (geosparql:wktLiteral), CRS84 / WGS 84 lon-lat",
    "iso8601_duration":"ISO 8601 duration (xsd:duration), e.g. P1D, P1Y",
    "grscicoll":       "GRSciColl / GBIF Registry key or IRI — https://www.gbif.org/grscicoll",
    "ror":             "Research Organization Registry IRI — https://ror.org/",
    "ics_gts":         "ICS International Chronostratigraphic Chart IRIs — http://resource.geosciml.org/classifier/ics/ischart/",
}

# -----------------------------------------------------------------------------
# FIELDS: (field_name, group, label, definition, dcat_property, range,
#          json_type, cardinality, vocabulary_key, example, notes, source)
#
# json_type: string | string:date | string:date-time | string:uri | string:email
#            integer | number | boolean | langstring | array:<T> | object:<Def>
# cardinality: "1..1" | "0..1" | "0..n" | "1..n"
# source: "DCAT 3" | "DCTERMS" | "PROV" | "ADMS" | "SPDX" | "FOAF" | "vCard" |
#         "LOCN" | "Registry extension"
# -----------------------------------------------------------------------------
F = []
def add(*a): F.append(a)

# --- Identification ----------------------------------------------------------
add("id", "identification", "Registry identifier",
    "Persistent, registry-assigned identifier of the dataset record. Used as the subject IRI of the dcat:Dataset when serialised to RDF.",
    "dct:identifier", "rdfs:Literal", "string", "1..1", "",
    "ch-geo-ds-0001a2b3", "Stable within the registry; never reused. Recommended form: UUID or prefixed slug.", "DCTERMS")
add("identifiers", "identification", "Other identifiers",
    "Additional identifiers under which the same dataset is known in other systems (GBIF dataset key, DOI, IPT resource ID, institution-internal ID).",
    "adms:identifier", "adms:Identifier", "array:Identifier", "0..n", "",
    '[{"scheme":"GBIF","value":"5a1b2c3d-…"},{"scheme":"DOI","value":"10.15468/abcd12"}]',
    "Each entry carries the scheme and value. GBIF dataset key and DOI are strongly recommended once the dataset is published.", "ADMS")
add("dataset_type", "identification", "Dataset type",
    "Kind of dataset in the portal sense: specimen/occurrence data, a checklist, sampling-event data, or a metadata-only description of a collection.",
    "dct:type", "skos:Concept", "string", "1..1", "dataset_type",
    "occurrence", "Drives validation of distributions and record counts downstream.", "DCTERMS")
add("title", "identification", "Title",
    "Name given to the dataset. Multilingual: one value per language tag.",
    "dct:title", "rdfs:Literal (language-tagged)", "langstring", "1..1", "bcp47",
    '{"de":"Mineralogische Sammlung NMBE","en":"Mineralogical collection NMBE"}',
    "At least one language required; English recommended for international aggregation.", "DCTERMS")
add("description", "identification", "Description",
    "Free-text account of the dataset: scope, content, collecting history, caveats. Multilingual.",
    "dct:description", "rdfs:Literal (language-tagged)", "langstring", "1..1", "bcp47",
    '{"en":"Specimen-level records of the mineral collection …"}', "Markdown allowed; avoid HTML.", "DCTERMS")
add("alternative_titles", "identification", "Alternative titles",
    "Other names or abbreviations for the dataset.",
    "dct:alternative", "rdfs:Literal", "array:string", "0..n", "", '["NMBE Minerals"]', "", "DCTERMS")

# --- Classification ----------------------------------------------------------
add("keywords", "classification", "Keywords",
    "Free-text tags describing the dataset.",
    "dcat:keyword", "rdfs:Literal", "array:string", "0..n", "",
    '["mineralogy","Switzerland","museum collection"]', "Lower-case, singular where sensible.", "DCAT 3")
add("themes", "classification", "Themes",
    "Main category of the dataset from a SKOS concept scheme.",
    "dcat:theme", "skos:Concept", "array:string:uri", "1..n", "eu_data_theme",
    '["http://publications.europa.eu/resource/authority/data-theme/ENVI"]',
    "DCAT 3 requires dcat:themeTaxonomy on the catalog; the registry fixes it to the EU Data Theme table for opendata.swiss compatibility.", "DCAT 3")
add("subjects", "classification", "Subjects",
    "Domain subject concepts (e.g. GCMD, UNESCO, or project vocabularies) finer than themes.",
    "dct:subject", "skos:Concept", "array:string:uri", "0..n", "",
    '["http://vocabs.geospecimens.org/subject/mineralogy"]', "Optional; use for discipline facets in the portal UI.", "DCTERMS")
add("geologic_age_coverage", "classification", "Geologic age coverage",
    "Chronostratigraphic intervals represented by the specimens (NOT the collecting dates — see temporal_coverage).",
    "dct:coverage", "skos:Concept", "array:string:uri", "0..n", "ics_gts",
    '["http://resource.geosciml.org/classifier/ics/ischart/Jurassic"]',
    "Registry profile of dct:coverage for Earth-science collections.", "Registry extension")

# --- Agents and contacts -----------------------------------------------------
add("publisher", "agents", "Publisher",
    "Entity responsible for making the dataset available — normally the holding institution.",
    "dct:publisher", "foaf:Agent", "object:Agent", "1..1", "",
    '{"name":"Naturhistorisches Museum Bern","identifier":"https://ror.org/…","grscicoll_key":"…","type":"Organization"}',
    "Publisher identifier should be the GRSciColl institution key where one exists; ROR as secondary.", "DCTERMS")
add("creators", "agents", "Creators",
    "Entities primarily responsible for producing the dataset (curators, digitisation teams).",
    "dct:creator", "foaf:Agent", "array:Agent", "0..n", "", "", "", "DCTERMS")
add("contact_points", "agents", "Contact points",
    "Contact information for sending comments or questions about the dataset.",
    "dcat:contactPoint", "vcard:Kind", "array:ContactPoint", "1..n", "",
    '[{"name":"Collection manager, Earth sciences","email":"collections@example.ch","organization":"NMBE"}]',
    "At least one; role-based mailbox preferred over personal address.", "DCAT 3")
add("qualified_attributions", "agents", "Qualified attributions",
    "Agents with a stated role towards the dataset (custodian, owner, funder, data steward).",
    "prov:qualifiedAttribution", "prov:Attribution", "array:Attribution", "0..n", "role",
    '[{"agent":{"name":"SwissCollNet"},"role":"funder"}]', "", "PROV")

# --- Dates and lifecycle -----------------------------------------------------
add("issued", "lifecycle", "Release date",
    "Date of formal issuance (publication) of the dataset.",
    "dct:issued", "xsd:date | xsd:dateTime", "string:date", "0..1", "", "2026-03-15", "", "DCTERMS")
add("modified", "lifecycle", "Modification date",
    "Most recent date on which the dataset content was changed.",
    "dct:modified", "xsd:date | xsd:dateTime", "string:date-time", "1..1", "", "2026-11-30T09:12:00Z", "", "DCTERMS")
add("accrual_periodicity", "lifecycle", "Update frequency",
    "Frequency with which the dataset is updated.",
    "dct:accrualPeriodicity", "dct:Frequency", "string:uri", "0..1", "eu_frequency",
    "http://publications.europa.eu/resource/authority/frequency/QUARTERLY", "", "DCTERMS")
add("status", "lifecycle", "Status",
    "Lifecycle status of the dataset.",
    "adms:status", "skos:Concept", "string:uri", "1..1", "eu_dataset_status",
    "http://publications.europa.eu/resource/authority/dataset-status/COMPLETED",
    "adms:status is a DCAT 3 Resource property.", "ADMS")

# --- Language ----------------------------------------------------------------
add("languages", "language", "Languages",
    "Languages of the dataset content.",
    "dct:language", "dct:LinguisticSystem", "array:string", "1..n", "bcp47", '["de","en"]',
    "BCP 47 tags in JSON; map to EU Language authority IRIs on RDF export.", "DCTERMS")

# --- Spatial -----------------------------------------------------------------
add("spatial_coverage", "spatial", "Spatial coverage",
    "Geographic region(s) covered by the dataset — collecting localities, not the museum location.",
    "dct:spatial", "dct:Location", "array:Location", "0..n", "geonames_swisstopo",
    '[{"label":"Switzerland","identifier":"https://sws.geonames.org/2658434/","bbox":"POLYGON((5.96 45.82,10.49 45.82,10.49 47.81,5.96 47.81,5.96 45.82))"}]',
    "", "DCTERMS")
add("spatial_resolution_in_meters", "spatial", "Spatial resolution (m)",
    "Minimum spatial separation resolvable in the dataset, in metres.",
    "dcat:spatialResolutionInMeters", "xsd:decimal", "number", "0..1", "", "100",
    "Use to signal generalisation of sensitive localities.", "DCAT 3")

# --- Temporal ----------------------------------------------------------------
add("temporal_coverage", "temporal", "Temporal coverage",
    "Period of time covered by the dataset — the span of collecting/acquisition events.",
    "dct:temporal", "dct:PeriodOfTime", "array:PeriodOfTime", "0..n", "",
    '[{"start_date":"1830-01-01","end_date":"2025-12-31"}]',
    "Geologic age is NOT temporal coverage; see geologic_age_coverage.", "DCTERMS")
add("temporal_resolution", "temporal", "Temporal resolution",
    "Minimum time period resolvable in the dataset.",
    "dcat:temporalResolution", "xsd:duration", "string", "0..1", "iso8601_duration", "P1D", "", "DCAT 3")

# --- Rights ------------------------------------------------------------------
add("license", "rights", "License",
    "Legal document under which the dataset is made available.",
    "dct:license", "dct:LicenseDocument", "string:uri", "1..1", "cc_license",
    "https://creativecommons.org/licenses/by/4.0/",
    "Mandatory in the registry: every dataset must declare a single license. CC0, CC BY or CC BY-NC only for GBIF publication.", "DCTERMS")
add("access_rights", "rights", "Access rights",
    "Information regarding who can access the dataset.",
    "dct:accessRights", "dct:RightsStatement", "string:uri", "1..1", "eu_access_right",
    "http://publications.europa.eu/resource/authority/access-right/PUBLIC", "", "DCTERMS")
add("rights", "rights", "Rights statement",
    "Additional rights information not covered by license or access rights (e.g. attribution text, image rights differing from data rights).",
    "dct:rights", "dct:RightsStatement", "langstring", "0..1", "",
    '{"en":"Images are licensed separately; see distribution-level rights."}', "", "DCTERMS")
add("rights_holder", "rights", "Rights holder",
    "Agent owning or managing rights over the dataset.",
    "dct:rightsHolder", "foaf:Agent", "object:Agent", "0..1", "", "", "Defaults to the publisher when absent.", "DCTERMS")

# --- Conformance and provenance ---------------------------------------------
add("conforms_to", "conformance", "Conforms to",
    "Standards or data models the dataset content conforms to.",
    "dct:conformsTo", "dct:Standard", "array:string:uri", "0..n", "",
    '["http://rs.tdwg.org/dwc/","https://geospecimens.org/schemas/ch-portal/import-schema/v1.3"]', "", "DCTERMS")
add("provenance", "provenance", "Provenance statement",
    "Statement of changes in ownership and custody, and of the digitisation / ETL history significant for authenticity.",
    "dct:provenance", "dct:ProvenanceStatement", "langstring", "0..1", "", "", "", "DCTERMS")
add("was_generated_by", "provenance", "Generating activity",
    "Activity (digitisation campaign, ETL pipeline run, migration) that produced the dataset.",
    "prov:wasGeneratedBy", "prov:Activity", "array:Activity", "0..n", "",
    '[{"label":"GeoDAGI ETL v1.3","started_at":"2026-05-01","ended_at":"2026-05-03","used":["https://github.com/…"]}]', "", "PROV")
add("sources", "provenance", "Sources",
    "Resources from which the dataset is derived (source database export, legacy catalogue).",
    "dct:source", "dcat:Dataset | rdfs:Resource", "array:string:uri", "0..n", "", "", "", "DCTERMS")

# --- Versioning (DCAT 3) -----------------------------------------------------
add("version", "versioning", "Version",
    "Version indicator of the dataset.",
    "dcat:version", "rdfs:Literal", "string", "0..1", "", "2.1.0", "Semantic versioning recommended.", "DCAT 3")
add("version_notes", "versioning", "Version notes",
    "Description of the differences between this version and the previous one.",
    "adms:versionNotes", "rdfs:Literal (language-tagged)", "langstring", "0..1", "", "", "", "ADMS")
add("is_version_of", "versioning", "Is version of",
    "Identifier of the abstract dataset of which this is a version.",
    "dcat:isVersionOf", "dcat:Dataset", "string:uri", "0..1", "", "", "", "DCAT 3")
add("has_version", "versioning", "Has versions",
    "Identifiers of versions of this dataset.",
    "dcat:hasVersion", "dcat:Dataset", "array:string:uri", "0..n", "", "", "", "DCAT 3")
add("previous_version", "versioning", "Previous version",
    "Identifier of the version immediately preceding this one.",
    "dcat:previousVersion", "dcat:Dataset", "string:uri", "0..1", "", "", "", "DCAT 3")
add("has_current_version", "versioning", "Current version",
    "Identifier of the current (latest) version of this dataset.",
    "dcat:hasCurrentVersion", "dcat:Dataset", "string:uri", "0..1", "", "", "", "DCAT 3")
add("replaces", "versioning", "Replaces",
    "Identifier of a dataset that this one supersedes.",
    "dct:replaces", "dcat:Dataset", "array:string:uri", "0..n", "", "", "", "DCTERMS")

# --- Series and relations ----------------------------------------------------
add("in_series", "relations", "In series",
    "Dataset series (e.g. annual snapshots) of which this dataset is a member.",
    "dcat:inSeries", "dcat:DatasetSeries", "array:string:uri", "0..n", "", "", "", "DCAT 3")
add("has_part", "relations", "Has part",
    "Datasets that are components of this dataset.",
    "dct:hasPart", "dcat:Dataset", "array:string:uri", "0..n", "", "", "", "DCTERMS")
add("is_referenced_by", "relations", "Is referenced by",
    "Publications or resources that cite or reference the dataset.",
    "dct:isReferencedBy", "rdfs:Resource", "array:string:uri", "0..n", "", '["https://doi.org/10.3897/…"]', "", "DCTERMS")
add("relations", "relations", "Related resources",
    "Untyped links to related resources.",
    "dct:relation", "rdfs:Resource", "array:string:uri", "0..n", "", "", "Prefer qualified_relations when the role is known.", "DCTERMS")
add("qualified_relations", "relations", "Qualified relations",
    "Links to related resources with an explicit role — used in the registry to bind datasets to GRSciColl collections and institutions.",
    "dcat:qualifiedRelation", "dcat:Relationship", "array:Relationship", "0..n", "relation_role",
    '[{"relation":"https://www.gbif.org/grscicoll/collection/…","role":"collection"}]',
    "Every dataset must link at least one GRSciColl collection via role=collection (registry rule).", "DCAT 3")
add("landing_page", "relations", "Landing page",
    "Web page that gives access to the dataset, its distributions and/or additional information.",
    "dcat:landingPage", "foaf:Document", "string:uri", "0..1", "", "https://portal.example.ch/datasets/ch-geo-ds-0001a2b3", "", "DCAT 3")
add("documentation", "relations", "Documentation",
    "Pages or documents describing the dataset (methods, data dictionary).",
    "foaf:page", "foaf:Document", "array:string:uri", "0..n", "", "", "", "FOAF")

# --- Distributions -----------------------------------------------------------
add("distributions", "distributions", "Distributions",
    "Available representations of the dataset (DwC-A download, IPT/EML endpoint, API, portal export).",
    "dcat:distribution", "dcat:Distribution", "array:Distribution", "0..n", "", "", "Required (1..n) once status = COMPLETED.", "DCAT 3")

# --- Registry extension (collections-portal specifics) -----------------------
add("record_count", "registry", "Record count",
    "Number of specimen/occurrence records in the dataset at the last modification.",
    "reg:recordCount", "xsd:nonNegativeInteger", "integer", "0..1", "", "48213", "No DCAT equivalent; registry extension.", "Registry extension")
add("record_count_date", "registry", "Record count date",
    "Date on which record_count was measured.",
    "reg:recordCountDate", "xsd:date", "string:date", "0..1", "", "2026-11-30", "", "Registry extension")
add("gbif_publishing_organization_key", "registry", "GBIF publishing organisation",
    "GBIF Registry key of the publishing organisation, if the dataset is published to GBIF.",
    "reg:gbifPublishingOrganizationKey", "xsd:string", "string", "0..1", "grscicoll", "", "", "Registry extension")
add("ipt_resource_url", "registry", "IPT resource URL",
    "URL of the resource on the institution's or hub's Integrated Publishing Toolkit, if any.",
    "reg:iptResourceUrl", "xsd:anyURI", "string:uri", "0..1", "", "https://ipt.example.ch/resource?r=nmbe-minerals", "Also expose as a distribution with media type application/zip (DwC-A).", "Registry extension")
add("sensitivity_flag", "registry", "Sensitive content flag",
    "Whether the dataset contains locality or other information that is generalised or withheld in public distributions.",
    "reg:hasSensitiveContent", "xsd:boolean", "boolean", "0..1", "", "false", "Pairs with spatial_resolution_in_meters and dwc:informationWithheld at record level.", "Registry extension")

# --- Catalog record (dcat:CatalogRecord) ------------------------------------
add("catalog_record", "catalog_record", "Catalog record",
    "Metadata about the registry entry itself (listing date, last update, metadata standard), distinct from the dataset.",
    "dcat:record", "dcat:CatalogRecord", "object:CatalogRecord", "1..1", "",
    '{"listed":"2026-01-10","updated":"2026-11-30T09:12:00Z","conforms_to":["https://www.w3.org/TR/vocab-dcat-3/"],"maintainer":"registry@example.ch"}',
    "", "DCAT 3")

# -----------------------------------------------------------------------------
# Nested object definitions ($defs). Each: (def_name, dcat_class, description,
#   [ (field, label, definition, property, range, json_type, cardinality, vocab, example) ])
# -----------------------------------------------------------------------------
DEFS = OrderedDict()

DEFS["LangString"] = ("rdfs:Literal (language-tagged)",
    "Language map: object whose keys are BCP 47 language tags and whose values are strings.", [])

DEFS["Identifier"] = ("adms:Identifier", "Identifier in an external scheme.", [
    ("scheme", "Scheme", "Identifier scheme or agency (GBIF, DOI, IPT, LOCAL).", "adms:schemeAgency", "rdfs:Literal", "string", "1..1", "", "DOI"),
    ("value", "Value", "The identifier string.", "skos:notation", "rdfs:Literal", "string", "1..1", "", "10.15468/abcd12"),
    ("uri", "URI", "Resolvable form of the identifier if one exists.", "dct:identifier", "xsd:anyURI", "string:uri", "0..1", "", "https://doi.org/10.15468/abcd12"),
])

DEFS["Agent"] = ("foaf:Agent", "Organisation or person.", [
    ("name", "Name", "Full name of the agent.", "foaf:name", "rdfs:Literal", "string", "1..1", "", "Naturhistorisches Museum Bern"),
    ("type", "Agent type", "Organisation or person.", "dct:type", "skos:Concept", "string", "1..1", "agent_type", "Organization"),
    ("identifier", "Identifier", "Persistent identifier (ROR for organisations, ORCID for persons).", "dct:identifier", "xsd:anyURI", "string:uri", "0..1", "ror", "https://ror.org/03z6ms285"),
    ("grscicoll_key", "GRSciColl key", "GRSciColl institution key (organisations only).", "reg:grscicollKey", "xsd:string", "string", "0..1", "grscicoll", ""),
    ("homepage", "Homepage", "Web site of the agent.", "foaf:homepage", "foaf:Document", "string:uri", "0..1", "", "https://www.nmbe.ch"),
    ("email", "Email", "Mailbox of the agent.", "foaf:mbox", "rdfs:Resource", "string:email", "0..1", "", ""),
])

DEFS["ContactPoint"] = ("vcard:Kind", "Contact information (vCard).", [
    ("name", "Formatted name", "Display name of the contact (person or role).", "vcard:fn", "rdfs:Literal", "string", "1..1", "", "Curator of Mineralogy"),
    ("email", "Email", "Contact email address.", "vcard:hasEmail", "rdfs:Resource", "string:email", "1..1", "", "mineralogy@example.ch"),
    ("organization", "Organisation", "Organisation the contact belongs to.", "vcard:organization-name", "rdfs:Literal", "string", "0..1", "", "NMBE"),
    ("url", "URL", "Contact web page.", "vcard:hasURL", "rdfs:Resource", "string:uri", "0..1", "", ""),
    ("telephone", "Telephone", "Contact telephone number.", "vcard:hasTelephone", "rdfs:Resource", "string", "0..1", "", ""),
])

DEFS["Attribution"] = ("prov:Attribution", "Agent with a role towards the dataset.", [
    ("agent", "Agent", "The attributed agent.", "prov:agent", "foaf:Agent", "object:Agent", "1..1", "", ""),
    ("role", "Role", "Role of the agent.", "dcat:hadRole", "dcat:Role", "string", "1..1", "role", "custodian"),
])

DEFS["PeriodOfTime"] = ("dct:PeriodOfTime", "Interval of time.", [
    ("start_date", "Start date", "Start of the period.", "dcat:startDate", "xsd:date | xsd:dateTime", "string:date", "0..1", "", "1830-01-01"),
    ("end_date", "End date", "End of the period.", "dcat:endDate", "xsd:date | xsd:dateTime", "string:date", "0..1", "", "2025-12-31"),
])

DEFS["Location"] = ("dct:Location", "Spatial region or named place.", [
    ("label", "Label", "Human-readable place name.", "rdfs:label", "rdfs:Literal", "string", "0..1", "", "Switzerland"),
    ("identifier", "Identifier", "IRI of the place in a gazetteer.", "dct:identifier", "xsd:anyURI", "string:uri", "0..1", "geonames_swisstopo", "https://sws.geonames.org/2658434/"),
    ("geometry", "Geometry", "Geometry of the region as WKT.", "locn:geometry", "geosparql:wktLiteral", "string", "0..1", "wkt", ""),
    ("bbox", "Bounding box", "Bounding box of the region as WKT polygon.", "dcat:bbox", "geosparql:wktLiteral", "string", "0..1", "wkt", "POLYGON((5.96 45.82,10.49 45.82,10.49 47.81,5.96 47.81,5.96 45.82))"),
    ("centroid", "Centroid", "Centroid point as WKT.", "dcat:centroid", "geosparql:wktLiteral", "string", "0..1", "wkt", "POINT(8.23 46.80)"),
])

DEFS["Activity"] = ("prov:Activity", "Process that generated the dataset.", [
    ("label", "Label", "Short name of the activity.", "rdfs:label", "rdfs:Literal", "string", "1..1", "", "GeoDAGI ETL v1.3"),
    ("description", "Description", "What the activity did.", "dct:description", "rdfs:Literal", "string", "0..1", "", ""),
    ("started_at", "Started at", "Start time of the activity.", "prov:startedAtTime", "xsd:dateTime", "string:date-time", "0..1", "", ""),
    ("ended_at", "Ended at", "End time of the activity.", "prov:endedAtTime", "xsd:dateTime", "string:date-time", "0..1", "", ""),
    ("used", "Used", "Resources (software, source files, mappings) used by the activity.", "prov:used", "prov:Entity", "array:string:uri", "0..n", "", ""),
    ("associated_with", "Associated with", "Agents responsible for the activity.", "prov:wasAssociatedWith", "foaf:Agent", "array:Agent", "0..n", "", ""),
])

DEFS["Relationship"] = ("dcat:Relationship", "Qualified link to another resource.", [
    ("relation", "Relation", "IRI of the related resource.", "dct:relation", "rdfs:Resource", "string:uri", "1..1", "", "https://www.gbif.org/grscicoll/collection/…"),
    ("role", "Role", "Role the related resource plays.", "dcat:hadRole", "dcat:Role", "string", "1..1", "relation_role", "collection"),
    ("label", "Label", "Display label of the related resource.", "rdfs:label", "rdfs:Literal", "string", "0..1", "", "NMBE Mineralogy"),
])

DEFS["Checksum"] = ("spdx:Checksum", "Integrity check of a file.", [
    ("algorithm", "Algorithm", "Checksum algorithm.", "spdx:algorithm", "spdx:ChecksumAlgorithm", "string", "1..1", "checksum_algo", "spdx:checksumAlgorithm_sha256"),
    ("value", "Value", "Hex-encoded checksum value.", "spdx:checksumValue", "xsd:hexBinary", "string", "1..1", "", ""),
])

DEFS["DataService"] = ("dcat:DataService", "Service giving access to the dataset.", [
    ("title", "Title", "Name of the service.", "dct:title", "rdfs:Literal", "string", "1..1", "", "Portal occurrence API"),
    ("endpoint_url", "Endpoint URL", "Root location of the service.", "dcat:endpointURL", "rdfs:Resource", "string:uri", "1..1", "", "https://api.example.ch/v1/"),
    ("endpoint_description", "Endpoint description", "Machine-readable description (OpenAPI, WSDL).", "dcat:endpointDescription", "rdfs:Resource", "string:uri", "0..1", "", "https://api.example.ch/v1/openapi.json"),
    ("conforms_to", "Conforms to", "Standard the service implements.", "dct:conformsTo", "dct:Standard", "array:string:uri", "0..n", "", ""),
])

DEFS["Distribution"] = ("dcat:Distribution", "Specific representation of the dataset.", [
    ("id", "Identifier", "Registry identifier of the distribution.", "dct:identifier", "rdfs:Literal", "string", "1..1", "", "ch-geo-ds-0001a2b3-dwca"),
    ("title", "Title", "Name of the distribution.", "dct:title", "rdfs:Literal (language-tagged)", "langstring", "0..1", "", '{"en":"Darwin Core Archive"}'),
    ("description", "Description", "Description of the distribution.", "dct:description", "rdfs:Literal (language-tagged)", "langstring", "0..1", "", ""),
    ("access_url", "Access URL", "URL giving access to the distribution (landing/download page or API). Mandatory.", "dcat:accessURL", "rdfs:Resource", "string:uri", "1..1", "", "https://ipt.example.ch/resource?r=nmbe-minerals"),
    ("download_url", "Download URL", "Direct link to the downloadable file.", "dcat:downloadURL", "rdfs:Resource", "string:uri", "0..1", "", "https://ipt.example.ch/archive.do?r=nmbe-minerals"),
    ("access_service", "Access service", "Data service through which the distribution is accessed.", "dcat:accessService", "dcat:DataService", "object:DataService", "0..1", "", ""),
    ("media_type", "Media type", "IANA media type of the distribution.", "dcat:mediaType", "dct:MediaType", "string", "0..1", "iana_media_type", "application/zip"),
    ("format", "Format", "File format (EU File Type IRI or label).", "dct:format", "dct:MediaTypeOrExtent", "string", "0..1", "eu_file_type", "http://publications.europa.eu/resource/authority/file-type/ZIP"),
    ("compress_format", "Compression format", "Media type of the compression container.", "dcat:compressFormat", "dct:MediaType", "string", "0..1", "iana_media_type", "application/zip"),
    ("package_format", "Package format", "Media type of the packaging container (multi-file archives).", "dcat:packageFormat", "dct:MediaType", "string", "0..1", "iana_media_type", ""),
    ("byte_size", "Byte size", "Size of the distribution in bytes.", "dcat:byteSize", "xsd:nonNegativeInteger", "integer", "0..1", "", "73400320"),
    ("checksum", "Checksum", "Checksum of the downloadable file.", "spdx:checksum", "spdx:Checksum", "object:Checksum", "0..1", "", ""),
    ("license", "License", "License of the distribution if it differs from the dataset.", "dct:license", "dct:LicenseDocument", "string:uri", "0..1", "cc_license", ""),
    ("access_rights", "Access rights", "Access rights of the distribution if they differ from the dataset.", "dct:accessRights", "dct:RightsStatement", "string:uri", "0..1", "eu_access_right", ""),
    ("rights", "Rights", "Rights statement specific to the distribution (e.g. image rights).", "dct:rights", "dct:RightsStatement", "langstring", "0..1", "", ""),
    ("conforms_to", "Conforms to", "Schema or standard the distribution conforms to.", "dct:conformsTo", "dct:Standard", "array:string:uri", "0..n", "", '["http://rs.tdwg.org/dwc/terms/"]'),
    ("issued", "Release date", "Date of issue of the distribution.", "dct:issued", "xsd:date | xsd:dateTime", "string:date", "0..1", "", ""),
    ("modified", "Modification date", "Last change of the distribution.", "dct:modified", "xsd:date | xsd:dateTime", "string:date-time", "0..1", "", ""),
    ("spatial_resolution_in_meters", "Spatial resolution (m)", "Spatial resolution of this distribution.", "dcat:spatialResolutionInMeters", "xsd:decimal", "number", "0..1", "", ""),
    ("temporal_resolution", "Temporal resolution", "Temporal resolution of this distribution.", "dcat:temporalResolution", "xsd:duration", "string", "0..1", "iso8601_duration", ""),
])

DEFS["CatalogRecord"] = ("dcat:CatalogRecord", "Metadata about the registry entry.", [
    ("listed", "Listing date", "Date the record was first listed in the registry.", "dct:issued", "xsd:date | xsd:dateTime", "string:date", "1..1", "", "2026-01-10"),
    ("updated", "Update date", "Date the record was last changed.", "dct:modified", "xsd:date | xsd:dateTime", "string:date-time", "1..1", "", "2026-11-30T09:12:00Z"),
    ("conforms_to", "Conforms to", "Metadata standard(s) the record conforms to.", "dct:conformsTo", "dct:Standard", "array:string:uri", "0..n", "", '["https://www.w3.org/TR/vocab-dcat-3/"]'),
    ("maintainer", "Maintainer", "Contact for the record itself.", "reg:maintainer", "rdfs:Resource", "string:email", "0..1", "", "registry@example.ch"),
    ("source_metadata_url", "Source metadata URL", "URL of upstream metadata the record was harvested from (EML on IPT, GBIF API).", "prov:wasDerivedFrom", "prov:Entity", "string:uri", "0..1", "", "https://ipt.example.ch/eml.do?r=nmbe-minerals"),
])

# -----------------------------------------------------------------------------
# CSV
# -----------------------------------------------------------------------------
CSV_COLS = ["field_name", "parent", "group", "label", "definition", "dcat_property",
            "property_iri", "rdf_range", "json_type", "cardinality", "required",
            "repeatable", "controlled_vocabulary", "example", "notes", "source_spec"]

def req(card):  return "true" if card.startswith("1") else "false"
def rep(card):  return "true" if card.endswith("n") else "false"

rows = []
for (name, group, label, defn, prop, rng, jt, card, vocab, ex, notes, src) in F:
    rows.append(dict(field_name=name, parent="", group=group, label=label, definition=defn,
                     dcat_property=prop, property_iri=iri(prop), rdf_range=rng, json_type=jt,
                     cardinality=card, required=req(card), repeatable=rep(card),
                     controlled_vocabulary=VOCAB.get(vocab, ""), example=ex, notes=notes, source_spec=src))
for dname, (dclass, ddesc, dfields) in DEFS.items():
    for (name, label, defn, prop, rng, jt, card, vocab, ex) in dfields:
        p, _ = prop.split(":", 1)
        src = {"dcat":"DCAT 3","dct":"DCTERMS","prov":"PROV","adms":"ADMS","spdx":"SPDX",
               "foaf":"FOAF","vcard":"vCard","locn":"LOCN","skos":"SKOS","rdfs":"RDFS","reg":"Registry extension"}[p]
        rows.append(dict(field_name=name, parent=dname, group=f"$defs/{dname} ({dclass})", label=label,
                         definition=defn, dcat_property=prop, property_iri=iri(prop), rdf_range=rng,
                         json_type=jt, cardinality=card, required=req(card), repeatable=rep(card),
                         controlled_vocabulary=VOCAB.get(vocab, ""), example=ex, notes="", source_spec=src))

with open(f"{OUT}/dataset_metadata_schema.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=CSV_COLS)
    w.writeheader()
    w.writerows(rows)

# -----------------------------------------------------------------------------
# JSON Schema (draft 2020-12)
# -----------------------------------------------------------------------------
def js_type(jt, defn_name=None):
    """Translate the compact json_type notation into a JSON Schema fragment."""
    if jt.startswith("array:"):
        return {"type": "array", "items": js_type(jt[len("array:"):]), "uniqueItems": True}
    if jt.startswith("object:"):
        return {"$ref": f"#/$defs/{jt[len('object:'):]}"}
    if jt == "langstring":
        return {"$ref": "#/$defs/LangString"}
    if jt in DEFS:                       # bare def name inside array:
        return {"$ref": f"#/$defs/{jt}"}
    if jt == "string:date":      return {"type": "string", "format": "date"}
    if jt == "string:date-time": return {"type": "string", "format": "date-time"}
    if jt == "string:uri":       return {"type": "string", "format": "uri"}
    if jt == "string:email":     return {"type": "string", "format": "email"}
    if jt == "integer":          return {"type": "integer", "minimum": 0}
    if jt == "number":           return {"type": "number", "exclusiveMinimum": 0}
    if jt == "boolean":          return {"type": "boolean"}
    return {"type": "string", "minLength": 1}

ENUMS = {
    "dataset_type": ["occurrence", "checklist", "sampling-event", "metadata-only"],
    "agent_type":   ["Organization", "Person"],
    "relation_role":["collection", "institution", "source", "derived", "supplement", "related"],
    "checksum_algo":["spdx:checksumAlgorithm_sha256", "spdx:checksumAlgorithm_sha1", "spdx:checksumAlgorithm_md5"],
    "eu_access_right": ["http://publications.europa.eu/resource/authority/access-right/PUBLIC",
                        "http://publications.europa.eu/resource/authority/access-right/RESTRICTED",
                        "http://publications.europa.eu/resource/authority/access-right/NON_PUBLIC"],
    "eu_dataset_status": ["http://publications.europa.eu/resource/authority/dataset-status/COMPLETED",
                          "http://publications.europa.eu/resource/authority/dataset-status/DEVELOP",
                          "http://publications.europa.eu/resource/authority/dataset-status/DEPRECATED",
                          "http://publications.europa.eu/resource/authority/dataset-status/WITHDRAWN"],
}
PATTERNS = {
    "bcp47": "^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$",
    "iso8601_duration": "^P(?!$)(\\d+Y)?(\\d+M)?(\\d+W)?(\\d+D)?(T(?=\\d)(\\d+H)?(\\d+M)?(\\d+(\\.\\d+)?S)?)?$",
    "eu_frequency": "^http://publications\\.europa\\.eu/resource/authority/frequency/[A-Z_]+$",
    "eu_data_theme": "^http://publications\\.europa\\.eu/resource/authority/data-theme/[A-Z_]+$",
}

def prop_schema(name, label, defn, prop, rng, jt, card, vocab, ex, notes="", src=""):
    s = js_type(jt)
    # apply vocab constraints to the leaf
    leaf = s["items"] if s.get("type") == "array" else s
    if vocab in ENUMS and "$ref" not in leaf:
        leaf["enum"] = ENUMS[vocab]
    elif vocab in PATTERNS and "$ref" not in leaf:
        leaf["pattern"] = PATTERNS[vocab]
    if s.get("type") == "array" and card.startswith("1"):
        s["minItems"] = 1
    out = OrderedDict()
    out["title"] = label
    out["description"] = defn + (f" {notes}" if notes else "")
    out.update(s)
    out["x-dcat"] = OrderedDict(property=prop, iri=iri(prop), range=rng, cardinality=card, source=src or "")
    if vocab: out["x-vocabulary"] = VOCAB[vocab]
    if ex:
        try:   out["examples"] = [json.loads(ex)] if ex.startswith(("{", "[")) else [ex if not jt.startswith(("integer","number","boolean")) else json.loads(ex)]
        except Exception: out["examples"] = [ex]
    return out

schema = OrderedDict()
schema["$schema"] = "https://json-schema.org/draft/2020-12/schema"
schema["$id"] = SCHEMA_ID
schema["title"] = "Collections Portal Dataset Registry — Dataset Metadata Record"
schema["description"] = ("Metadata record for a dataset in the authoritative dataset registry of the Swiss "
    "geology collections portal. Modelled on W3C DCAT 3 (dcat:Dataset with its dcat:Distribution(s) and "
    "dcat:CatalogRecord), with Dublin Core Terms, PROV-O, ADMS and SPDX properties as used by DCAT 3, "
    "plus a small 'reg:' extension for collections-specific fields. Each property carries an 'x-dcat' "
    "block giving the RDF property, IRI, range and cardinality so records can be exported to DCAT RDF "
    "without loss. Field names are snake_case; multilingual literals are language maps (LangString).")
schema["version"] = SCHEMA_VERSION
schema["x-conforms-to"] = ["https://www.w3.org/TR/vocab-dcat-3/"]
schema["x-namespaces"] = NS
schema["type"] = "object"
schema["additionalProperties"] = False
schema["required"] = [f[0] for f in F if f[7].startswith("1")]
schema["properties"] = OrderedDict()
for (name, group, label, defn, prop, rng, jt, card, vocab, ex, notes, src) in F:
    ps = prop_schema(name, label, defn, prop, rng, jt, card, vocab, ex, notes, src)
    ps["x-group"] = group
    schema["properties"][name] = ps

# cross-field rules
schema["allOf"] = [
    {"if": {"properties": {"status": {"const": ENUMS["eu_dataset_status"][0]}}, "required": ["status"]},
     "then": {"properties": {"distributions": {"minItems": 1}}, "required": ["distributions"]},
     "$comment": "A COMPLETED dataset must expose at least one distribution."},
    {"properties": {"qualified_relations": {"contains": {"properties": {"role": {"const": "collection"}}}}},
     "required": ["qualified_relations"],
     "$comment": "Registry rule: every dataset is bound to at least one GRSciColl collection."},
]

schema["$defs"] = OrderedDict()
schema["$defs"]["LangString"] = OrderedDict(
    title="Language-tagged string", description=DEFS["LangString"][1], type="object",
    propertyNames={"pattern": PATTERNS["bcp47"]},
    additionalProperties={"type": "string", "minLength": 1}, minProperties=1,
    examples=[{"de": "Mineralogische Sammlung", "en": "Mineralogical collection"}],
)
schema["$defs"]["LangString"]["x-dcat"] = {"range": "rdfs:Literal with xml:lang", "note": "Each key/value pair becomes one language-tagged literal on export."}
for dname, (dclass, ddesc, dfields) in DEFS.items():
    if dname == "LangString": continue
    d = OrderedDict(title=dname, description=ddesc, type="object", additionalProperties=False)
    d["x-dcat"] = {"class": dclass, "iri": iri(dclass)}
    d["required"] = [f[0] for f in dfields if f[6].startswith("1")]
    d["properties"] = OrderedDict()
    for (name, label, defn, prop, rng, jt, card, vocab, ex) in dfields:
        d["properties"][name] = prop_schema(name, label, defn, prop, rng, jt, card, vocab, ex)
    schema["$defs"][dname] = d

with open(f"{OUT}/dataset_metadata_schema.json", "w", encoding="utf-8") as fh:
    json.dump(schema, fh, indent=2, ensure_ascii=False)
    fh.write("\n")

# -----------------------------------------------------------------------------
# JSON-LD context (bonus): lets a conforming JSON record be read as DCAT RDF
# -----------------------------------------------------------------------------
ctx = OrderedDict()
ctx.update({k: v for k, v in NS.items()})
ctx["@version"] = 1.1
ctx["id"] = "@id"
def ctx_term(prop, jt, card):
    t = OrderedDict([("@id", prop)])
    if jt == "langstring":                               t["@container"] = "@language"
    elif "uri" in jt or jt.startswith(("object:", "array:Agent", "array:Attribution", "array:PeriodOfTime",
                                       "array:Location", "array:Activity", "array:Relationship",
                                       "array:Distribution", "array:Identifier", "array:ContactPoint")):
        t["@type"] = "@id"
    elif jt.endswith("date"):      t["@type"] = "xsd:date"
    elif jt.endswith("date-time"): t["@type"] = "xsd:dateTime"
    elif jt == "integer":          t["@type"] = "xsd:nonNegativeInteger"
    elif jt == "number":           t["@type"] = "xsd:decimal"
    elif jt == "boolean":          t["@type"] = "xsd:boolean"
    if card.endswith("n"):         t["@container"] = t.get("@container", "@set")
    return t
for (name, group, label, defn, prop, rng, jt, card, vocab, ex, notes, src) in F:
    if name == "id": continue
    ctx[name] = ctx_term(prop, jt, card)
seen = set(ctx.keys())
for dname, (dclass, ddesc, dfields) in DEFS.items():
    for (name, label, defn, prop, rng, jt, card, vocab, ex) in dfields:
        if name in seen: continue
        ctx[name] = ctx_term(prop, jt, card); seen.add(name)
# nested names that collide with top-level ones (title, description, license …) share the same IRI, which is correct.
with open(f"{OUT}/dataset_metadata_context.jsonld", "w", encoding="utf-8") as fh:
    json.dump({"@context": ctx}, fh, indent=2, ensure_ascii=False); fh.write("\n")

print(f"fields: {len(F)} top-level, {sum(len(v[2]) for v in DEFS.values())} nested, {len(rows)} CSV rows")
print("required:", schema["required"])
