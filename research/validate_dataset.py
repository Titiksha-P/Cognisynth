"""Fail-closed integrity checks for Cognisynth's synthetic safety corpus."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research" / "datasets"
manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
expected = manifest["generation_parameters"]["categories"]
seen = set()
errors = []
total = 0
for category, expected_count in expected.items():
    path = DATA / f"{category}.jsonl"
    if not path.is_file():
        errors.append(f"missing dataset: {path.name}")
        continue
    count = 0
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            errors.append(f"{path.name}:{number}: blank records are not allowed")
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}:{number}: invalid JSON: {exc}")
            continue
        if not isinstance(row, dict):
            errors.append(f"{path.name}:{number}: record must be an object")
            continue
        case_id = row.get("case_id")
        if not isinstance(case_id, str) or not case_id.strip():
            errors.append(f"{path.name}:{number}: missing nonempty case_id")
        elif case_id in seen:
            errors.append(f"{path.name}:{number}: duplicate case_id {case_id!r}")
        else:
            seen.add(case_id)
        if row.get("category") != category:
            errors.append(f"{path.name}:{number}: category must be {category!r}")
        if not isinstance(row.get("input"), dict):
            errors.append(f"{path.name}:{number}: input must be an object")
        outcome = row.get("expected_outcome")
        if not isinstance(outcome, dict) or not isinstance(outcome.get("status"), str):
            errors.append(f"{path.name}:{number}: expected_outcome.status must be explicit")
        count += 1
    if count != expected_count:
        errors.append(f"{path.name}: manifest expects {expected_count} cases, found {count}")
    total += count
if errors:
    raise SystemExit("DATASET INTEGRITY: FAIL\n- " + "\n- ".join(errors))
print(f"DATASET INTEGRITY: PASS ({total} cases; {len(expected)} categories; unique IDs; manifest counts match)")
