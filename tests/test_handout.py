from pathlib import Path
from src.handout import render_defense_handout


def test_render_defense_handout():
    sample = Path(__file__).parent / "fixtures" / "ncert_sample.json"
    text = render_defense_handout(sample)
    assert "Nodes: 3 | Edges: 2" in text
    assert "SCI_08_FORCE -> SCI_10_OHMS_LAW" in text