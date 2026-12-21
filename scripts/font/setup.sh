#!/usr/bin/env bash
# Creates .venv with the font toolchain (nanoemoji, picosvg, skia-pathops, resvg, ninja) and the parity renderer.
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 -m venv .venv
.venv/bin/pip install -q --upgrade pip
.venv/bin/pip install -q -r scripts/font/requirements.txt
echo "toolchain ready: $(.venv/bin/nanoemoji --helpshort >/dev/null 2>&1 && echo nanoemoji ok)"
