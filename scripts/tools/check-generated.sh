#!/usr/bin/env bash
# Regenerates every SVG set and fails if src/ differs from the committed files (generators are the source of truth).
set -euo pipefail
cd "$(dirname "$0")/../.."

python3 scripts/smileys/gen.py
python3 scripts/people/gen.py
python3 scripts/flags/gen.py
python3 scripts/flags/gen.py --lane subdiv
python3 scripts/flags/gen.py --lane web
python3 scripts/symbols/gen.py
python3 scripts/world/gen.py
python3 scripts/preview/gen.py
python3 scripts/extended/gen.py
python3 scripts/extended/gen.py --preview

if [ -n "$(git status --porcelain -- src)" ]; then
  echo "Generated SVGs differ from the committed files:" >&2
  git status --porcelain -- src | head -50 >&2
  echo "Re-run the generators and commit the result (never hand-edit src/)." >&2
  exit 1
fi
echo "src/ matches the generators."
