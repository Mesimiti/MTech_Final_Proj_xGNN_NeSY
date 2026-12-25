from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class EdgeProvenance:
    src: str
    dst: str
    source_id: str
    confidence: float
    verified: bool = False


def filter_approved_edges(
    edges: Iterable[EdgeProvenance],
    min_confidence: float = 0.85,
    require_verified: bool = True,
) -> List[EdgeProvenance]:
    approved: List[EdgeProvenance] = []
    for edge in edges:
        if not edge.source_id.strip():
            raise ValueError(f"Missing source_id for edge {edge.src}->{edge.dst}")
        if not (0.0 <= edge.confidence <= 1.0):
            raise ValueError(f"Invalid confidence {edge.confidence} for edge {edge.src}->{edge.dst}")
        if require_verified and not edge.verified:
            continue
        if edge.confidence < min_confidence:
            continue
        approved.append(edge)
    return approved