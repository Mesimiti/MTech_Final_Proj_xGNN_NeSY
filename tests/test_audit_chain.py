from src.audit_chain import build_learning_path
from src.schema import ConceptNode, validate_prerequisite_dag


def test_build_learning_path_excludes_mastered():
    nodes = [
        ConceptNode(concept_id="MATH_06_RATIOS", prerequisites=[]),
        ConceptNode(concept_id="SCI_08_FORCE", prerequisites=["MATH_06_RATIOS"]),
        ConceptNode(concept_id="SCI_10_OHMS_LAW", prerequisites=["SCI_08_FORCE"]),
    ]
    dag = validate_prerequisite_dag(nodes)

    path = build_learning_path(dag, "SCI_10_OHMS_LAW", mastered_concepts=["MATH_06_RATIOS"])
    assert path == ["SCI_08_FORCE", "SCI_10_OHMS_LAW"]