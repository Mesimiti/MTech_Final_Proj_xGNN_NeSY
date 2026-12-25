# MTech_Final_Proj_xGNN_NeSY (Knowledge Without Barriers)

## Scope & Naming
- Project: VNIT Nagpur M.Tech Major Project — Knowledge Without Barriers.
- Milestones: Phase 1 defense on January 2, 2027; Phase 2 PAL integration in Summer 2027.
- Strict exclusion: Never reference or brand "Smriti AI" in code, docs, or comments.

## Architecture Invariants
- Canonical concept IDs stay language-agnostic.
- Track A (benchmark KT / GNN cognitive modeling) stays separate from Track B (Hindi/English label & alias bridge; Marathi swap-ready).
- Keep spatial_meta decoupled from semantic node attributes.
- Never silently mutate raw fixtures; add tests under tests/.

## Commands
- Activate venv: .\.venv\Scripts\Activate.ps1
- Sanity gates: python -m pytest -v
