from pathlib import Path
from typing import Iterable
from src.audit_chain import build_learning_path
from src.defense_brief import build_readiness_snapshot
from src.schema import ConceptNode, validate_prerequisite_dag
import json


def render_defense_handout(
    fixture_path: Path,
    target_concept: str = "SCI_10_OHMS_LAW",
    mastered_concepts: Iterable[str] = ("MATH_06_RATIOS",),
) -> str:
    mastered = list(mastered_concepts)
    snap = build_readiness_snapshot(fixture_path, mastered_concepts=mastered)
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    nodes = [
        ConceptNode(
            concept_id=c["concept_id"],
            labels=c["labels"],
            prerequisites=c["prerequisites"],
        )
        for c in payload["concepts"]
    ]
    dag = validate_prerequisite_dag(nodes)
    path = build_learning_path(dag, target_concept=target_concept, mastered_concepts=mastered)

    lines = [
        "# Knowledge Without Barriers — Phase 1 Defense Handout",
        f"- Nodes: {snap['node_count']} | Edges: {snap['edge_count']}",
        f"- Eligible Next: {', '.join(snap['eligible_next']) or 'None'}",
        f"- Learning Path ({target_concept}): {' -> '.join(path)}",
        f"- Coverage Gaps: {snap['coverage_gaps']}",
    ]
    return "\n".join(lines) + "\n"

if __name__ == "__main__":
    sample = Path("tests/fixtures/ncert_sample.json")
    print(render_defense_handout(sample), end="")
