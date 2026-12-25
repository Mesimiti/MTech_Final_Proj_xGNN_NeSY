from pathlib import Path
from src.pipeline import run_fixture_pipeline


def test_end_to_end_pipeline():
    sample = Path(__file__).parent / "fixtures" / "ncert_sample.json"
    out = run_fixture_pipeline(
        sample,
        mastered_concepts=["MATH_06_RATIOS"],
        query_surface="बल तथा दाब",
        query_lang="hi",
    )
    assert out["query"]["resolved_id"] == "SCI_08_FORCE"
    assert out["eligible_next"] == ["SCI_08_FORCE"]
    assert out["edge_index"] == [(0, 1), (1, 2)]