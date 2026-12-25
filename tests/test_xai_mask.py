from src.graph_export import export_coo_edge_index
from src.schema import ConceptNode, validate_prerequisite_dag
from src.xai_mask import build_prerequisite_explanation_mask


def test_prerequisite_explanation_mask():
    nodes = [
        ConceptNode(concept_id="MATH_06_RATIOS", prerequisites=[]),
        ConceptNode(concept_id="SCI_08_FORCE", prerequisites=["MATH_06_RATIOS"]),
        ConceptNode(concept_id="SCI_10_OHMS_LAW", prerequisites=["SCI_08_FORCE"]),
    ]
    dag = validate_prerequisite_dag(nodes)
    node_to_idx, edge_index = export_coo_edge_index(dag)

    out = build_prerequisite_explanation_mask(
        dag=dag,
        target_concept="SCI_10_OHMS_LAW",
        mastered_concepts=["MATH_06_RATIOS"],
        edge_index=edge_index,
        node_to_idx=node_to_idx,
    )
    assert out["missing_prerequisites"] == ["SCI_08_FORCE"]
    assert out["edge_mask"] == [0, 1]