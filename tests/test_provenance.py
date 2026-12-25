import pytest
from src.provenance import EdgeProvenance, filter_approved_edges


def test_filter_approved_edges():
    edges = [
        EdgeProvenance("MATH_06_RATIOS", "SCI_08_FORCE", "ncert_sci_08", 0.92, verified=True),
        EdgeProvenance("SCI_08_FORCE", "SCI_10_OHMS_LAW", "auto_extract", 0.95, verified=False),
        EdgeProvenance("SCI_08_FORCE", "SCI_10_OHMS_LAW", "ncert_sci_10", 0.70, verified=True),
    ]
    approved = filter_approved_edges(edges, min_confidence=0.85, require_verified=True)
    assert len(approved) == 1
    assert approved[0].source_id == "ncert_sci_08"


def test_missing_source_id_rejected():
    with pytest.raises(ValueError, match="Missing source_id"):
        filter_approved_edges([EdgeProvenance("A", "B", "   ", 0.9, verified=True)])