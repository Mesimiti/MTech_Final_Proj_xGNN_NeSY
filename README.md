# MTech_Final_Proj_xGNN_NeSY

Neuro-symbolic (NeSy) and explainable GNN (xGNN) backbone for **Knowledge Without Barriers** (VNIT Nagpur M.Tech Major Project — Phase 1: January 2, 2027; Phase 2: Summer 2027).

- **Track A:** Cognitive & prerequisite GNN modeling against KT baselines.
- **Track B:** Canonical concept IDs with Hindi/English grounding (swap-ready for Marathi).
- **Guardrails:** Deterministic DAG validation, prerequisite-chain checks, and XAI masks.

## Phase 1 Baseline (January 2, 2027 Defense)
- **Guardrails:** Private repository, no public license pending provisional filing, zero raw datasets in Git, and strict exclusion of *Smriti AI*.
- **Core Modules:** `src/schema.py`, `src/bridge.py`, `src/gating.py`, `src/graph_export.py`, `src/xai_mask.py`, `src/bkt.py`, `src/provenance.py`, `src/anomaly.py`, `src/budget.py`, `src/marathi_ready.py`, `src/pipeline.py`, `src/defense_brief.py`.
- **Verification:** `python -m pytest -q` (18 deterministic tests), `python -m src.defense_brief`, `python -m src.pipeline`.
