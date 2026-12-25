import json
from pathlib import Path
from typing import Any, Dict, Iterable
from src.bridge import ConceptAliasRecord
from src.gating import eligible_next_concepts
from src.graph_export import export_coo_edge_index
from src.marathi_ready import verify_indic_coverage
from src.schema import ConceptNode, validate_prerequisite_dag


def build_readiness_snapshot(
    fixture_path: Path,
    mastered_concepts: Iterable[str] = (),
    required_langs: Iterable[str] = ("en", "hi", "mr"),
) -> Dict[str, Any]:
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    concepts = payload["concepts"]

    nodes = [
        ConceptNode(
            concept_id=c["concept_id"],
            labels=c["labels"],
            prerequisites=c["prerequisites"],
        )
        for c in concepts
    ]
    dag = validate_prerequisite_dag(nodes)
    node_to_idx, edge_index = export_coo_edge_index(dag)

    records = [
        ConceptAliasRecord(
            concept_id=c["concept_id"],
            labels=c["labels"],
            aliases=c.get("aliases", {}),
        )
        for c in concepts
    ]
    coverage_gaps = verify_indic_coverage(records, required_langs=required_langs)

    return {
        "node_count": len(node_to_idx),
        "edge_count": len(edge_index),
        "eligible_next": eligible_next_concepts(dag, mastered_concepts),
        "coverage_gaps": coverage_gaps,
    }

if __name__ == "__main__":
    default_fixture = Path("tests/fixtures/ncert_sample.json")
    snapshot = build_readiness_snapshot(
        default_fixture,
        mastered_concepts=["MATH_06_RATIOS"],
    )
    print(json.dumps(snapshot, ensure_ascii=False, indent=2))
