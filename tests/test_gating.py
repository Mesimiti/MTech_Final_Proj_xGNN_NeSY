from src.gating import eligible_next_concepts
from src.schema import ConceptNode, validate_prerequisite_dag


def test_prerequisite_gating_blocks_unmet_edges():
    nodes = [
        ConceptNode(concept_id="MATH_06_RATIOS", prerequisites=[]),
        ConceptNode(concept_id="SCI_08_FORCE", prerequisites=["MATH_06_RATIOS"]),
        ConceptNode(concept_id="SCI_10_OHMS_LAW", prerequisites=["SCI_08_FORCE"]),
    ]
    dag = validate_prerequisite_dag(nodes)

    assert eligible_next_concepts(dag, mastered_concepts=[]) == ["MATH_06_RATIOS"]
    assert eligible_next_concepts(dag, mastered_concepts=["MATH_06_RATIOS"]) == ["SCI_08_FORCE"]
    assert eligible_next_concepts(
        dag, mastered_concepts=["MATH_06_RATIOS", "SCI_08_FORCE"]
    ) == ["SCI_10_OHMS_LAW"]