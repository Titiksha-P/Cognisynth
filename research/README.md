# Cognisynth research fixtures

Synthetic deterministic software-validation records, not operator observations or certified safety evidence. JSONL records contain case_id, category, input, expected_outcome and rationale. Blueprint records use current UIBlueprint fields. Fault-injection records are harness descriptors, not direct validate_payload inputs. Expected outcomes are not execution results.

For blueprint cases, evaluate with validate_payload and record accepted, violation codes and SAFE_FALLBACK equality. Categories: valid, malformed, boundary, state_transitions, unreachable_graphs, adversarial, safety_violations, fault_injection.
