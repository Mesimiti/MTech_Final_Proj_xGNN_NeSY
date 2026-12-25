from pathlib import Path


def test_defense_docs_contain_required_sections():
    root = Path(__file__).resolve().parent.parent
    form2 = (root / "docs" / "form2_provisional_draft.md").read_text(encoding="utf-8")
    outline = (root / "docs" / "phase1_defense_outline.md").read_text(encoding="utf-8")
    handoff = (root / "docs" / "phase2_handoff.md").read_text(encoding="utf-8")

    assert "## 1. Field of the Invention" in form2
    assert "## 6. Embodiments & Claims Hooks" in form2
    assert "## Live 90-Second Defense Verification" in outline
    assert "python -m src.pipeline" in outline
    assert "v0.1.0-phase1-baseline" in handoff
    assert "Smriti AI" not in form2 and "Smriti AI" not in outline and "Smriti AI" not in handoff