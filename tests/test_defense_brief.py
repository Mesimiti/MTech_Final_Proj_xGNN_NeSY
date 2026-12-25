from pathlib import Path
from src.defense_brief import build_readiness_snapshot


def test_readiness_snapshot_fixture():
    sample = Path(__file__).parent / "fixtures" / "ncert_sample.json"
    snap = build_readiness_snapshot(sample, mastered_concepts=["MATH_06_RATIOS"])
    assert snap["node_count"] == 3
    assert snap["edge_count"] == 2
    assert snap["eligible_next"] == ["SCI_08_FORCE"]
    assert snap["coverage_gaps"] == {
        "MATH_06_RATIOS": ["mr"],
        "SCI_08_FORCE": ["mr"],
        "SCI_10_OHMS_LAW": ["mr"],
    }