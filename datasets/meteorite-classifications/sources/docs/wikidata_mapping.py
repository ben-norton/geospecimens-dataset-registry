"""Curated Wikidata equivalences for meteorite_classification_tree.json nodes.

Each node_id maps to:
  qid    primary Wikidata item, or None when Wikidata has no item for the concept
  match  SKOS mapping predicate from the tree node to the Wikidata item
  note   why the match was chosen, or why there is none
  related  list of (qid, relation) for secondary links:
           type_specimen  - the meteorite the group is named after / defined by
           sole_member    - the only meteorite(s) in the node
           lithology      - generic rock-type item matching the node's lithology
           possible_duplicate - a second Wikidata item for the same concept
           overlap        - item that partially overlaps the node
Lookups run against Wikidata on 2026-10-18 (SPARQL subclass-of-meteorite sweep plus label search).
"""

M = {}


def m(node_id, qid=None, match=None, note="", related=None, review=False):
    M[node_id] = dict(qid=qid, match=match, note=note, related=related or [], review=review)


NONE = "No Wikidata item for this concept (checked 2026-10-18)."

# --- Chondrites -------------------------------------------------------------
m("chondrites", "Q48361", "exactMatch")
m("chondrites/carbonaceous", "Q1062169", "exactMatch")
m("chondrites/carbonaceous/ci", "Q1023686", "closeMatch",
  "Wikidata has the CI group only; the CI clan holds just that group.")
m("chondrites/carbonaceous/ci/ci", "Q1023686", "exactMatch",
  related=[("Q19934076", "type_specimen")])
m("chondrites/carbonaceous/cm-co", note=NONE + " No clan-level item.")
m("chondrites/carbonaceous/cm-co/cm", "Q85749906", "exactMatch",
  related=[("Q4292728", "type_specimen")])
m("chondrites/carbonaceous/cm-co/co", "Q7103521", "relatedMatch",
  "Q7103521 is a conflated item: its English label and enwiki article are the Ornans meteorite, "
  "its German label and dewiki article are the CO-Chondrit group. No clean CO group item exists.",
  related=[("Q4045987", "type_specimen")], review=True)
m("chondrites/carbonaceous/cr", note=NONE + " Q104530641 is the CR group, not the clan.")
m("chondrites/carbonaceous/cr/cb", "Q104532912", "exactMatch",
  related=[("Q816732", "possible_duplicate"), ("Q107074869", "type_specimen")])
m("chondrites/carbonaceous/cr/cb/cba", note=NONE,
  related=[("Q107074869", "type_specimen"), ("Q104744385", "type_specimen")])
m("chondrites/carbonaceous/cr/cb/cbb", note=NONE,
  related=[("Q104524247", "type_specimen")])
m("chondrites/carbonaceous/cr/ch", note=NONE,
  related=[("Q24113698", "type_specimen")])
m("chondrites/carbonaceous/cr/cr", "Q104530641", "exactMatch",
  related=[("Q104530451", "type_specimen")])
m("chondrites/carbonaceous/cv-ck", note=NONE + " No clan-level item.")
m("chondrites/carbonaceous/cv-ck/cv", "Q133570109", "exactMatch",
  related=[("Q24120927", "type_specimen")])
m("chondrites/carbonaceous/cv-ck/cv/cvox", note=NONE)
m("chondrites/carbonaceous/cv-ck/cv/cvoxa", note=NONE,
  related=[("Q1930079", "type_specimen")])
m("chondrites/carbonaceous/cv-ck/cv/cvoxb", note=NONE)
m("chondrites/carbonaceous/cv-ck/cv/cvred", note=NONE,
  related=[("Q24120927", "type_specimen")])
m("chondrites/carbonaceous/cv-ck/ck", "Q104530711", "exactMatch")
m("chondrites/carbonaceous/cl", note=NONE,
  related=[("Q107400048", "type_specimen")])
m("chondrites/carbonaceous/c-ung", note=NONE)
m("chondrites/enstatite", "Q1344401", "exactMatch")
m("chondrites/enstatite/eh-el", "Q1344401", "closeMatch",
  "The EH-EL clan has the same membership as the enstatite chondrite class; Wikidata has one item for both.")
m("chondrites/enstatite/eh-el/eh", note=NONE)
m("chondrites/enstatite/eh-el/el", note=NONE)
m("chondrites/ordinary", "Q1195475", "exactMatch")
m("chondrites/ordinary/h-l-ll", "Q1195475", "closeMatch",
  "The H-L-LL clan has the same membership as the ordinary chondrite class; Wikidata has one item for both.")
m("chondrites/ordinary/h-l-ll/h", "Q2964436", "exactMatch")
m("chondrites/ordinary/h-l-ll/h-l", note=NONE)
m("chondrites/ordinary/h-l-ll/l", "Q2964429", "exactMatch")
m("chondrites/ordinary/h-l-ll/l-ll", note=NONE)
m("chondrites/ordinary/h-l-ll/ll", "Q2964430", "exactMatch")
m("chondrites/r", "Q2175717", "exactMatch", related=[("Q104530393", "type_specimen")])
m("chondrites/k", "Q1721861", "exactMatch", related=[("Q104742643", "type_specimen")])
m("chondrites/chondrite-ung", note=NONE)

# --- Primitive achondrites -----------------------------------------------------
m("primitive-achondrites", "Q13426235", "exactMatch")
m("primitive-achondrites/aca-lod", note=NONE + " Only the acapulcoite and lodranite groups have items.")
m("primitive-achondrites/aca-lod/acapulcoite", "Q4672098", "exactMatch")
m("primitive-achondrites/aca-lod/lodranite", "Q351051", "exactMatch")
m("primitive-achondrites/brachinite", "Q4953289", "exactMatch",
  related=[("Q4953288", "type_specimen")])
m("primitive-achondrites/ureilite", "Q840224", "exactMatch")
m("primitive-achondrites/win-iab-iiicd", note=NONE + " No clan-level item.")
m("primitive-achondrites/win-iab-iiicd/winonaite", "Q429213", "exactMatch",
  related=[("Q8025899", "type_specimen")])
m("primitive-achondrites/win-iab-iiicd/iab", "Q5968272", "exactMatch",
  "Wikidata 'IAB meteorite' is a subclass of both iron meteorite and primitive achondrite, as here.")
for sub in ["iab-mg", "iab-sll", "iab-slm", "iab-slh", "iab-shl", "iab-shh", "iab-ung"]:
    m(f"primitive-achondrites/win-iab-iiicd/iab/{sub}", note=NONE)
m("primitive-achondrites/win-iab-iiicd/iiicd", "Q14565709", "exactMatch",
  "Q14565709 has no subclass-of statement in Wikidata, so it does not surface in a meteorite-class sweep.")
m("primitive-achondrites/enstatite-achondrite", note=NONE)
m("primitive-achondrites/enstatite-achondrite/enstatite-achondrite-ung", note=NONE)
m("primitive-achondrites/achondrite-prim-ung", note=NONE)

# --- Differentiated achondrites -------------------------------------------------
m("differentiated-achondrites", note=(
    "No equivalent. Wikidata 'achondrite' (Q340587) also contains the primitive achondrites, "
    "and 'asteroidal achondrite' (Q39385124) leaves out lunar and martian meteorites; "
    "neither includes the irons and stony-irons that this division holds."),
  related=[("Q340587", "overlap"), ("Q39385124", "overlap")])
m("differentiated-achondrites/angrite", "Q747347", "exactMatch",
  related=[("Q4763888", "type_specimen")])
m("differentiated-achondrites/aubrite", "Q781004", "exactMatch")
m("differentiated-achondrites/hed", "Q536491", "exactMatch")
m("differentiated-achondrites/hed/diogenite", "Q1826065", "exactMatch")
m("differentiated-achondrites/hed/diogenite/olivine-diogenite", note=NONE)
m("differentiated-achondrites/hed/eucrite", "Q3089004", "exactMatch")
m("differentiated-achondrites/hed/eucrite/cumulate-eucrite", note=NONE)
m("differentiated-achondrites/hed/eucrite/mg-rich-eucrite", note=NONE)
m("differentiated-achondrites/hed/howardite", "Q3133332", "exactMatch")
m("differentiated-achondrites/iron", "Q827989", "exactMatch")
for g, q in [("ic", None), ("iiab", "Q5971169"), ("iic", "Q15075070"), ("iid", None),
             ("iie", "Q5971190"), ("iif", None), ("iig", "Q17029152"), ("iiiab", None),
             ("iiie", None), ("iiif", None), ("iva", None), ("ivb", "Q5975464"),
             ("ungrouped-iron", None)]:
    if q:
        m(f"differentiated-achondrites/iron/{g}", q, "exactMatch")
    else:
        m(f"differentiated-achondrites/iron/{g}", note=NONE)
m("differentiated-achondrites/lunar", "Q952474", "exactMatch")
lunar_lith = {
    "anorthosite": ["Q567788"],
    "basalt": ["Q43338"],
    "basaltic-breccia": ["Q191250"],
    "basalt-anorthosite-breccia": ["Q191250"],
    "basalt-gabbro-breccia": ["Q191250"],
    "feldspathic-breccia": ["Q191250"],
    "feldspathic-melt-breccia": ["Q976105"],
    "feldspathic-melt-rock": ["Q976105"],
    "fragmental-breccia": ["Q191250"],
    "gabbro": ["Q46947"],
    "melt-breccia": ["Q976105"],
    "norite": ["Q1468713"],
    "olivine-gabbro": ["Q46947"],
    "olivine-gabbronorite": ["Q51879548"],
    "troctolite": ["Q2095256"],
    "troctolitic-anorthosite": ["Q567788"],
    "troctolitic-anorthosite-melt-breccia": ["Q976105"],
    "troctolitic-melt-breccia": ["Q976105"],
    "troctolitic-melt-rock": ["Q976105"],
}
for sub, liths in lunar_lith.items():
    m(f"differentiated-achondrites/lunar/{sub}",
      note=NONE + " Linked to the generic rock type only (relation 'lithology'), which is not an equivalence.",
      related=[(q, "lithology") for q in liths])
m("differentiated-achondrites/martian", "Q913970", "exactMatch")
m("differentiated-achondrites/martian/chassignite", "Q39532350", "exactMatch",
  related=[("Q174066", "type_specimen")])
m("differentiated-achondrites/martian/nakhlite", "Q6960589", "exactMatch",
  related=[("Q1082769", "type_specimen")])
m("differentiated-achondrites/martian/orthopyroxenite", note=NONE,
  related=[("Q47580", "sole_member"), ("Q7104903", "lithology")])
m("differentiated-achondrites/martian/shergottite", "Q9336003", "exactMatch",
  related=[("Q2975736", "type_specimen")])
m("differentiated-achondrites/martian/polymict-breccia", note=NONE,
  related=[("Q2596468", "sole_member")])
m("differentiated-achondrites/martian/augite-basalt", note=NONE,
  related=[("Q104530266", "sole_member")])
m("differentiated-achondrites/martian/vesicular-basalt", note=NONE + " NWA 16272 has no item either.")
m("differentiated-achondrites/mesosiderite", "Q947207", "exactMatch")
for s in "abc":
    m(f"differentiated-achondrites/mesosiderite/mesosiderite-{s}", note=NONE)
m("differentiated-achondrites/pallasite", "Q1067440", "exactMatch")
m("differentiated-achondrites/pallasite/main-group-pallasite", "Q7127751", "exactMatch")
m("differentiated-achondrites/pallasite/eagle-station-pallasite", "Q5325263", "exactMatch",
  related=[("Q5325264", "type_specimen")])
m("differentiated-achondrites/pallasite/pyroxene-pallasite", "Q7263730", "exactMatch")
m("differentiated-achondrites/pallasite/ungrouped-pallasite", note=NONE)
m("differentiated-achondrites/achondrite-ung", note=NONE)
