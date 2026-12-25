# Phase 2 Handoff — Knowledge Without Barriers
- **Frozen Baseline:** `v0.1.0-phase1-baseline` (20 deterministic pytest checks, zero raw data bloat, no public license).
- **Guardrails:** Private repo, no excluded personal branding, LF line endings via `.gitattributes`.

## Planned Phase 2 Integrations (Colab / Summer 2027)
1. **Neural Perception & GNN Training:** Run PyTorch Geometric / encoder experiments off-disk (Colab/GPU); keep only compact metrics & config JSONs in Git.
2. **Pipeline Wiring:** Connect `src/xai_mask.py`, `src/bkt.py`, and `src/provenance.py` into `src/pipeline.py` behind a deterministic flag.
3. **Indic Expansion:** Populate Marathi (`mr`) labels/aliases in fixture/evaluation sets and re-run `verify_indic_coverage`.