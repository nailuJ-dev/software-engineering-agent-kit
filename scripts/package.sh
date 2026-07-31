#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="${1:-$ROOT/dist}"
"$ROOT/scripts/verify.sh"
python "$ROOT/scripts/package_release.py" "$OUT"
