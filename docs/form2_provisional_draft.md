# Form 2 Provisional Specification Draft — Knowledge Without Barriers

- **Title:** Neuro-Symbolic and Explainable Graph Neural Network Architecture for Prerequisite-Constrained Bilingual Concept Retrieval
- **Target Context:** VNIT Nagpur M.Tech Major Project (Phase 1 defense: January 2, 2027; Phase 2 PAL integration: Summer 2027)
- **Repository Guardrail:** Private repository, no license pending provisional filing receipt.

## 1. Field of the Invention
Adaptive educational systems, knowledge tracing, graph-based prerequisite modeling, and bilingual (English/Hindi, extensible to Indic languages) concept retrieval.

## 2. Background & Technical Problem
Conventional knowledge-tracing and retrieval systems either treat concept mastery as unconstrained sequence prediction—allowing recommendations that skip prerequisite dependencies—or couple linguistic surface forms directly to graph nodes, causing ambiguity across scripts, aliases, and regional curricula.

## 3. Summary of the System Architecture
1. **Language-Agnostic Canonical Schema (`src/schema.py`):** Assigns immutable concept identifiers and separates prerequisite DAG validation from spatial/layout metadata (`spatial_meta`).
2. **Bilingual Alias & Label Bridge (`src/bridge.py`):** Maps normalized surface labels and aliases across languages (e.g., English and Hindi, swap-ready for Marathi) to canonical concept IDs while rejecting ambiguous collisions.
3. **Neuro-Symbolic Prerequisite Gating (Track A / Phase 1–2):** Constrains GNN/KT inference and explanation masks using acyclic prerequisite edges so downstream mastery estimates remain auditable.

## 4. Verification & Reproducibility Hooks
Deterministic fixture-backed unit tests validate DAG acyclicity, missing-prerequisite rejection, collision detection, and bilingual roundtrip resolution prior to full-corpus training.

## 5. Filing Notes (To Confirm with VNIT Advisor / IPR Cell)
- Applicant/assignee ownership and inventor list.
- Formal drawings / block diagrams for Form 2 attachment.
- Exact priority/filing date record prior to any public disclosure.

## 6. Embodiments & Claims Hooks (For Provisional Review)
1. **Decoupled Canonical Graph Representation:** A computer-implemented system storing curriculum concepts under language-agnostic immutable identifiers, where spatial/layout attributes (`spatial_meta`) are structurally isolated from topological prerequisite edges and excluded from GNN message passing.
2. **Collision-Safe Multilingual Surface Bridge:** A deterministic normalization and lookup layer mapping surface labels and aliases across at least two scripts/languages (e.g., English and Hindi, extensible to Marathi) onto canonical concept identifiers, configured to raise an error on ambiguous cross-concept collisions rather than overwriting entries.
3. **Prerequisite-Constrained Next-Concept Gating:** A topological gating module enforcing acyclic prerequisite dependencies such that downstream concepts are masked/blocked from candidate recommendation or explanation until all predecessor nodes satisfy mastery criteria.
4. **Deterministic Graph Export & Verification Harness:** Reproducible serialization of validated DAGs into sorted node-index mappings and COO edge-index tuples, verified by fixture-backed regression checks prior to downstream neural training.
