import pytest
from src.schema import ConceptNode, validate_prerequisite_dag


def test_valid_dag_and_bilingual_labels():
    nodes = [
        ConceptNode(concept_id="MATH_06_RATIOS", labels={"en": "Ratios", "hi": "अनुपात"}),
        ConceptNode(
            concept_id="SCI_10_OHMS_LAW",
            labels={"en": "Ohm's Law", "hi": "ओम का नियम"},
            prerequisites=["MATH_06_RATIOS"],
        ),
    ]
    dag = validate_prerequisite_dag(nodes)
    assert dag.number_of_nodes() == 2
    assert ("MATH_06_RATIOS", "SCI_10_OHMS_LAW") in dag.edges()


def test_cycle_rejected():
    nodes = [
        ConceptNode(concept_id="A", prerequisites=["B"]),
        ConceptNode(concept_id="B", prerequisites=["A"]),
    ]
    with pytest.raises(ValueError, match="cycle"):
        validate_prerequisite_dag(nodes)
