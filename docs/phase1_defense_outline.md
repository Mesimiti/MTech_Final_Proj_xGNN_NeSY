# Phase 1 Defense Outline - Knowledge Without Barriers
- Venue / Context: VNIT Nagpur M.Tech Major Project (Cohort 3B)
- Defense Date: January 2, 2027
- Repository: MTech_Final_Proj_xGNN_NeSY (Private, no license pending provisional filing receipt)

## Slide-by-Slide Blueprint (10-12 Minutes)
1. Title & Motivation: Closing prerequisite gaps and bilingual retrieval friction in NCERT/STEM learning.
2. Core Invariants: Canonical IDs, decoupled spatial_meta, deterministic DAG validation, Track A vs. Track B separation.
3. System Architecture: Raw Curriculum -> Track B (BilingualBridge EN/HI, Marathi-ready) + Canonical IDs -> DAG Validator -> Eligible-Next Gating -> Phase 2 xGNN/KT.
4. Schema & DAG Guard (src/schema.py): Pydantic validation, missing-prerequisite checks, cycle rejection.
5. Bilingual Bridge (src/bridge.py): Normalized surface lookup, fallback labels, ambiguity errors.
6. Prerequisite Gating (src/gating.py): Topological eligibility filtering.
7. Verification & CI: 6 passing deterministic fixture tests; zero raw dataset bloat in Git.
8. IP & Phase 2 Plan: Form 2 provisional draft, Colab-backed full KT/GNN runs, Summer 2027 PAL integration.