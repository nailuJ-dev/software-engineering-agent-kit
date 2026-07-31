from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / "catalog/skills.json").read_text(encoding="utf-8"))
failures: list[str] = []
for path in sorted((ROOT / "evals/skills").glob("*.json")):
    scenario = json.loads(path.read_text(encoding="utf-8"))
    skill = catalog[scenario["skill"]]
    triggers = [item.lower() for item in skill["triggers"]]
    for query in scenario["positive"]:
        if not any(trigger in query.lower() for trigger in triggers):
            failures.append(
                f"{path.name}: positive scenario lacks catalog trigger: {query}"
            )
    for query in scenario["negative"]:
        if any(trigger in query.lower() for trigger in triggers):
            failures.append(
                f"{path.name}: negative scenario contains catalog trigger: {query}"
            )
if failures:
    print("\n".join(failures), file=sys.stderr)
    raise SystemExit(1)
print(
    "Static trigger fixtures valid: "
    f"{len(list((ROOT / 'evals/skills').glob('*.json')))} skills"
)
