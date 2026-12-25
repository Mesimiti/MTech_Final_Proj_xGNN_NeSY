import json
from pathlib import Path
from src.bridge import BilingualBridge, ConceptAliasRecord
from src.schema import ConceptNode, validate_prerequisite_dag


def test_fixture_dag_and_bridge_roundtrip():
    fixture_path = Path(__file__).parent / "fixtures" / "ncert_sample.json"
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))
    concepts = payload["concepts"]

    nodes = [
        ConceptNode(
            concept_id=item["concept_id"],
            labels=item["labels"],
            prerequisites=item["prerequisites"],
        )
        for item in concepts
    ]
    dag = validate_prerequisite_dag(nodes)
    assert list(dag.edges()) == [
        ("MATH_06_RATIOS", "SCI_08_FORCE"),
        ("SCI_08_FORCE", "SCI_10_OHMS_LAW"),
    ]

    bridge = BilingualBridge(
        [
            ConceptAliasRecord(
                concept_id=item["concept_id"],
                labels=item["labels"],
                aliases=item.get("aliases", {}),
            )
            for item in concepts
        ]
    )
    resolved_id = bridge.resolve("बल तथा दाब", lang="hi")
    assert resolved_id == "SCI_08_FORCE"
    assert bridge.label_for(resolved_id, lang="en") == "Force and Pressure"
