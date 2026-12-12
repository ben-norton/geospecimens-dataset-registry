#!/usr/bin/env bash
# Prepare and push a dataset release. Tagging and the GitHub Release are done by
# CI (.github/workflows/release.yml) when the commit lands on main; this script
# just makes sure the commit is release-ready.
#
# Usage:
#   scripts/release.sh <dataset-id> [YYYY-MM-DD]     (default: automatic — today)
set -euo pipefail
ID="${1:?usage: scripts/release.sh <dataset-id> [YYYY-MM-DD]}"
DIR="datasets/$ID"
cd "$(git rev-parse --show-toplevel)"
[ -d "$DIR" ] || { echo "no such dataset: $DIR" >&2; exit 1; }
[ -f "$DIR/dictionary.csv" ] || { echo "$DIR has no dictionary.csv — every dataset must have one" >&2; exit 1; }

python scripts/build_schema.py "$DIR"
if [ -n "${2:-}" ]; then python scripts/stamp.py "$DIR" --version "$2"; else python scripts/stamp.py "$DIR" --bump; fi
VERSION=$(python -c "import json;print(json.load(open('$DIR/datapackage.json'))['version'])")
grep -q "^## $VERSION" "$DIR/CHANGELOG.md" || { echo "add a '## $VERSION' entry to $DIR/CHANGELOG.md, then re-run" >&2; exit 1; }
python scripts/validate.py "$DIR" --strict
python scripts/check_versions.py >/dev/null || { python scripts/check_versions.py; exit 1; }

git add "$DIR"
git commit -m "release($ID): $VERSION"
git push origin HEAD
echo "pushed $ID $VERSION — once on main, CI tags $ID/$VERSION, publishes the release and rebuilds the catalog"
