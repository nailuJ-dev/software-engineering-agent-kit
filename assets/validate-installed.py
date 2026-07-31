#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
manifest_path = root / ".software-engineering-kit.json"
if not manifest_path.is_file():
    print("agent kit manifest is missing", file=sys.stderr)
    raise SystemExit(1)
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
failures: list[str] = []
for item in manifest.get("files", []):
    path = root / item["path"]
    if not path.is_file():
        failures.append(f"missing: {item['path']}")
        continue
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != item["sha256"]:
        failures.append(f"hash mismatch: {item['path']}")
if failures:
    print("\n".join(failures), file=sys.stderr)
    raise SystemExit(1)
print(f"Agent kit installation valid: {len(manifest.get('files', []))} files")
