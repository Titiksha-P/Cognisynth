# Executable research evaluation

Run from the repository root with Python 3.10+ and Pydantic v2 installed:

```bash
python -m pip install "pydantic>=2.7,<3.0"
python research/evaluate.py
```

The runner loads every JSONL dataset and calls the actual `validate_payload` / `validate_proposal` functions. Fault-injection descriptors use deterministic mock clients to exercise the real `compile_blueprint` boundary without network calls or API keys.

Outputs are written to `research/results/`:
- `execution_results.jsonl`: fixture and generated mutation execution records.
- `passed_cases.csv`, `failed_cases.csv`: scored cases.
- `safety_violations.csv`: validator rejections and any false acceptances.
- `coverage_report.json`: fixture coverage and false-acceptance denominator/rate.
- `research_evaluation_report.md`: run summary and mutation results.

## False-acceptance definition

The runner creates a deterministic suite of deliberately unsafe mutations of `SAFE_FALLBACK`. The false-acceptance rate is:

`unsafe candidates accepted by validate_payload / all generated unsafe candidates`

This is a finite, targeted software mutation suite, not exhaustive state-space coverage or a real-world failure probability. A zero observed false-acceptance rate must not be presented as proof of operational safety or certification.

All test inputs are synthetic. No external model API or network access is required.
