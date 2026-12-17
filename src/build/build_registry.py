#!/usr/bin/env python3
"""Build the registry index from the datasets on disk and the release tags in git.

Outputs (all generated — never edit by hand):
    registry.json        machine-readable catalog of every dataset and every version
    registry.csv         flat one-row-per-version table
    docs/index.md        browsable catalog for GitHub Pages / the README

Versions are discovered from git tags of the form <dataset-id>/<YYYY-MM-DD>.
The *current* version comes from each datapackage.json in the working tree.
For each tagged version the datapackage.json is read from the tag, so hashes
and sizes in the index are those of the released files.

Usage:
    python src/build/build_registry.py [--repo-url https://github.com/<owner>/<repo>]
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATASETS = REPO / "datasets"


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True, check=False).stdout


def detect_repo_url() -> str:
    url = git("remote", "get-url", "origin").strip()
    if url.startswith("git@github.com:"):
        url = "https://github.com/" + url[len("git@github.com:"):]
    return url.removesuffix(".git") or "https://github.com/OWNER/REPO"


def tags_for(dataset_id: str) -> list[str]:
    out = git("tag", "--list", f"{dataset_id}/*")
    versions = sorted(t.split("/", 1)[1] for t in out.split() if "/" in t)
    return versions


def package_at_tag(dataset_id: str, version: str) -> dict | None:
    raw = git("show", f"{dataset_id}/{version}:datasets/{dataset_id}/datapackage.json")
    try:
        return json.loads(raw) if raw else None
    except json.JSONDecodeError:
        return None


def summarize(pkg: dict, dataset_id: str, version: str, repo_url: str, is_current: bool) -> dict:
    tag = f"{dataset_id}/{version}"
    resources = []
    for r in pkg.get("resources", []):
        if isinstance(r.get("path"), str):
            resources.append({
                "name": r.get("name"),
                "path": r["path"],
                "bytes": r.get("bytes"),
                "hash": r.get("hash"),
                "url": f"{repo_url}/releases/download/{tag}/{r['path']}",
            })
    return {
        "version": version,
        "tag": tag,
        "current": is_current,
        "modified": pkg.get("modified"),
        "release": f"{repo_url}/releases/tag/{tag}",
        "tree": f"{repo_url}/tree/{tag}/datasets/{dataset_id}",
        "resources": resources,
    }


def build(repo_url: str) -> dict:
    datasets = []
    for d in sorted(p for p in DATASETS.iterdir() if (p / "datapackage.json").exists()):
        pkg = json.loads((d / "datapackage.json").read_text(encoding="utf-8"))
        dataset_id = d.name
        current = str(pkg.get("version"))
        released = tags_for(dataset_id)

        versions = []
        for v in released:
            tagged = package_at_tag(dataset_id, v) or pkg
            versions.append(summarize(tagged, dataset_id, v, repo_url, v == current))
        if current not in released:
            entry = summarize(pkg, dataset_id, current, repo_url, True)
            entry["unreleased"] = True
            versions.append(entry)
        versions.sort(key=lambda e: e["version"], reverse=True)

        datasets.append({
            "id": dataset_id,
            "title": pkg.get("title"),
            "description": pkg.get("description"),
            "keywords": pkg.get("keywords", []),
            "licenses": pkg.get("licenses", []),
            "contributors": pkg.get("contributors", []),
            "citation": pkg.get("citation"),
            "created": pkg.get("created"),
            "modified": pkg.get("modified"),
            "current_version": current,
            "latest_release": released[-1] if released else None,
            "path": f"datasets/{dataset_id}",
            "datapackage": f"{repo_url}/blob/main/datasets/{dataset_id}/datapackage.json",
            "versions": versions,
        })

    return {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": "geospecimens-dataset-registry",
        "title": "geospecimens.org Dataset Registry",
        "homepage": repo_url,
        "generated": git("log", "-1", "--format=%cI").strip() or None,
        "commit": git("rev-parse", "HEAD").strip() or None,
        "dataset_count": len(datasets),
        "datasets": datasets,
    }


def write_outputs(index: dict) -> None:
    (REPO / "registry.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    with (REPO / "registry.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["dataset_id", "title", "version", "current", "released", "modified", "tag", "release_url", "data_hash", "data_bytes"])
        for ds in index["datasets"]:
            for v in ds["versions"]:
                data = next((r for r in v["resources"] if r["name"] == "data"), {})
                w.writerow([ds["id"], ds["title"], v["version"], v["current"], not v.get("unreleased", False),
                            v["modified"], v["tag"], v["release"], data.get("hash"), data.get("bytes")])

    lines = ["# Dataset registry", "", f"{index['dataset_count']} dataset(s). Generated from `registry.json`; do not edit.", "",
             "| Dataset | Current version | Latest release | Modified | Versions |", "|---|---|---|---|---|"]
    for ds in index["datasets"]:
        rel = f"[{ds['latest_release']}]({ds['versions'][0]['release']})" if ds["latest_release"] else "—"
        lines.append(f"| [{ds['title']}]({ds['datapackage']}) (`{ds['id']}`) | {ds['current_version']} | {rel} | {ds['modified']} | {len(ds['versions'])} |")
    for ds in index["datasets"]:
        lines += ["", f"## {ds['title']} (`{ds['id']}`)", "", ds.get("description") or "", ""]
        if ds.get("citation"):
            lines += [f"**Cite:** {ds['citation']}", ""]
        lines += ["| Version | Status | Modified | Release | data.csv sha256 |", "|---|---|---|---|---|"]
        for v in ds["versions"]:
            data = next((r for r in v["resources"] if r["name"] == "data"), {})
            status = "unreleased" if v.get("unreleased") else ("current" if v["current"] else "")
            lines.append(f"| [{v['version']}]({v['tree']}) | {status} | {v['modified']} | [release]({v['release']}) | `{(data.get('hash') or '')[7:19]}…` |")
    (REPO / "docs" / "index.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo-url", default=None, help="https://github.com/<owner>/<repo> (default: from git remote)")
    args = ap.parse_args(argv)
    index = build(args.repo_url or detect_repo_url())
    write_outputs(index)
    print(f"registry.json: {index['dataset_count']} dataset(s), "
          f"{sum(len(d['versions']) for d in index['datasets'])} version(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
