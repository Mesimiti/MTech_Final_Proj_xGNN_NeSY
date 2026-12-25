from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class ArtifactBudget:
    name: str
    size_mb: float
    max_mb: float
    tier: str = "edge"


def check_artifact_budgets(items: Iterable[ArtifactBudget]) -> List[str]:
    violations: List[str] = []
    for item in items:
        if item.size_mb < 0 or item.max_mb <= 0:
            raise ValueError(f"Invalid budget bounds for {item.name}")
        if item.size_mb > item.max_mb:
            violations.append(
                f"{item.name} ({item.tier}): {item.size_mb:.2f} MB > {item.max_mb:.2f} MB"
            )
    return violations