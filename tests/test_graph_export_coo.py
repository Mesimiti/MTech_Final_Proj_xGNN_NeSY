from src.graph_export import export_coo_edge_index
from src.schema import ConceptNode, validate_prerequisite_dag


def test_deterministic_coo_export():
    nodes = [
        ConceptNode(concept_id="SCI_08_FORCE", prerequisites=["MATH_06_RATIOS"]),
        ConceptNode(concept_id="MATH_06_RATIOS", prerequisites=[]),
    ]
    dag = validate_prerequisite_dag(nodes)
    node_to_idx, edge_index = export_coo_edge_index(dag)

    assert node_to_idx == {"MATH_06_RATIOS": 0, "SCI_08_FORCE": 1}
    assert edge_index == [(0, 1)]