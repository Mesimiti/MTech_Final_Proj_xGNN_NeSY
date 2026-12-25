---
name: verify-gates
description: Run Phase 1 sanity gates (schema, DAG acyclicity, PyG tensors, model checks, prerequisite guardrails) and summarize pass/fail status. Use after changing src/ or data/.
---

# Verify Phase 1 Gates

1. Run `python -m pytest -v` in the active `.venv`.
2. Report pass/fail grouped by Gate 1–5.
3. Confirm no "Smriti AI" references appear in code, docs, or comments.
