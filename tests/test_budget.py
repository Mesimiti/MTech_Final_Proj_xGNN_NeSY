import pytest
from src.budget import ArtifactBudget, check_artifact_budgets


def test_edge_budget_flags_oversized_artifact():
    items = [
        ArtifactBudget("quantized_gnn_head", size_mb=3.8, max_mb=5.0, tier="edge"),
        ArtifactBudget("full_encoder_ckpt", size_mb=85.0, max_mb=5.0, tier="edge"),
    ]
    violations = check_artifact_budgets(items)
    assert violations == ["full_encoder_ckpt (edge): 85.00 MB > 5.00 MB"]


def test_invalid_budget_raises():
    with pytest.raises(ValueError, match="Invalid budget"):
        check_artifact_budgets([ArtifactBudget("bad", size_mb=-1.0, max_mb=5.0)])