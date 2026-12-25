import json
from pathlib import Path
from typing import Any, Dict, Iterable
from src.bridge import BilingualBridge, ConceptAliasRecord
from src.gating import eligible_next_concepts
from src.graph_export import export_coo_edge_index
from src.schema import ConceptNode, validate_prerequisite_dag


def run_fixture_pipeline(
    fixture_path: Path,
    mastered_concepts: Iterable[str],
    query_surface: str,
    query_lang: str = "hi",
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

    bridge = BilingualBridge(
        [
            ConceptAliasRecord(
                concept_id=c["concept_id"],
                labels=c["labels"],
                aliases=c.get("aliases", {}),
            )
            for c in concepts
        ]
    )

    resolved_id = bridge.resolve(query_surface, lang=query_lang)
    eligible = eligible_next_concepts(dag, mastered_concepts)
    node_to_idx, edge_index = export_coo_edge_index(dag)

    return {
        "query": {"surface": query_surface, "lang": query_lang, "resolved_id": resolved_id},
        "eligible_next": eligible,
        "node_to_idx": node_to_idx,
        "edge_index": edge_index,
    }


if __name__ == "__main__":
    sample = Path("tests/fixtures/ncert_sample.json")
    result = run_fixture_pipeline(
        sample,
        mastered_concepts=["MATH_06_RATIOS"],
        query_surface="बल तथा दाब",
        query_lang="hi",
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))