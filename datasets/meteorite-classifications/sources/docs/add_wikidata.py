"""Write curated Wikidata equivalences into meteorite_classification_tree.json.

Adds to every node (before `children`):
  wikidata_qid, wikidata_uri, wikidata_label, wikidata_match,
  wikidata_note, wikidata_review, wikidata_related
and writes a flat crosswalk CSV alongside.

Usage:
  python add_wikidata.py --tree meteorite_classification_tree.json \
      --labels wikidata_labels_2026-10-18.json --out meteorite_classification_tree.json \
      --crosswalk meteorite_wikidata_crosswalk.csv
"""
import argparse
import csv
import json
from collections import OrderedDict

from wikidata_mapping import M

WD_PAGE = "https://www.wikidata.org/wiki/{}"  # same URI form as pipeline_columns_v2.csv
RETRIEVED = "2026-10-18"


def enrich(node, labels):
    spec = M[node["node_id"]]
    qid = spec["qid"]
    new = OrderedDict()
    for k, v in node.items():
        if k == "children":
            continue
        if k.startswith("wikidata_"):
            continue  # idempotent re-runs
        new[k] = v
    new["wikidata_qid"] = qid or ""
    new["wikidata_uri"] = WD_PAGE.format(qid) if qid else ""
    new["wikidata_label"] = labels.get(qid, "") if qid else ""
    new["wikidata_match"] = f"skos:{spec['match']}" if qid else ""
    new["wikidata_note"] = spec["note"]
    new["wikidata_review"] = spec["review"]
    new["wikidata_related"] = [
        {"qid": q, "uri": WD_PAGE.format(q), "label": labels[q], "relation": rel}
        for q, rel in spec["related"]
    ]
    new["children"] = [enrich(c, labels) for c in node["children"]]
    return new


def flatten(nodes):
    for n in nodes:
        yield n
        yield from flatten(n["children"])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--tree", required=True)
    ap.add_argument("--labels", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--crosswalk", required=True)
    a = ap.parse_args()

    tree = json.load(open(a.tree, encoding="utf-8"), object_pairs_hook=OrderedDict)
    labels = json.load(open(a.labels, encoding="utf-8"))
    missing = [q for s in M.values() for q in ([s["qid"]] if s["qid"] else []) + [r[0] for r in s["related"]]
               if q not in labels]
    if missing:
        raise SystemExit(f"QIDs without verified labels: {sorted(set(missing))}")

    tree["sources"]["wikidata"] = f"Wikidata, https://www.wikidata.org/ (items verified {RETRIEVED})."
    tree["wikidata_mapping"] = OrderedDict([
        ("retrieved", RETRIEVED),
        ("uri_pattern", WD_PAGE.format("{qid}")),
        ("match_predicates", {
            "skos:exactMatch": "Wikidata item denotes the same concept as the node.",
            "skos:closeMatch": "Same membership, different rank: Wikidata has one item where the tree has a clan and a class or group.",
            "skos:relatedMatch": "Usable link with a known defect; wikidata_review is true and wikidata_note explains.",
        }),
        ("related_relations", {
            "type_specimen": "Meteorite the group is named after or defined by (an individual meteorite, not a class).",
            "sole_member": "Individual meteorite(s) making up the whole node.",
            "lithology": "Generic rock type matching the node's lithology; not an equivalence.",
            "possible_duplicate": "Second Wikidata item that appears to describe the same concept.",
            "overlap": "Item that partly overlaps the node's scope.",
        }),
        ("usage", "Emit wikidata_uri as an equivalent only when wikidata_match is skos:exactMatch, "
                  "or skos:closeMatch if rank-level precision is not required. Nodes with an empty "
                  "wikidata_qid have no Wikidata item; fall back to the nearest ancestor with an exactMatch."),
    ])
    tree["tree"] = [enrich(n, labels) for n in tree["tree"]]

    # keep `tree` as the last key
    t = tree.pop("tree")
    tree["tree"] = t

    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(tree, f, ensure_ascii=False, indent=2)
        f.write("\n")

    nodes = list(flatten(tree["tree"]))
    by_id = {n["node_id"]: n for n in nodes}

    def nearest(n):
        while n:
            if n["wikidata_match"] == "skos:exactMatch":
                return n
            n = by_id.get(n["parent_id"])
        return None

    with open(a.crosswalk, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["node_id", "label", "rank", "metbull_label", "wikidata_qid", "wikidata_uri",
                    "wikidata_label", "wikidata_match", "wikidata_review",
                    "nearest_exact_ancestor_qid", "related_qids", "wikidata_note"])
        for n in nodes:
            anc = nearest(n)
            w.writerow([n["node_id"], n["label"], n["rank"], n["metbull_label"], n["wikidata_qid"],
                        n["wikidata_uri"], n["wikidata_label"], n["wikidata_match"],
                        "true" if n["wikidata_review"] else "false",
                        anc["wikidata_qid"] if anc else "",
                        "; ".join(f"{r['qid']} ({r['relation']})" for r in n["wikidata_related"]),
                        n["wikidata_note"]])

    from collections import Counter
    c = Counter(n["wikidata_match"] or "none" for n in nodes)
    print(len(nodes), "nodes;", dict(c))


if __name__ == "__main__":
    main()
