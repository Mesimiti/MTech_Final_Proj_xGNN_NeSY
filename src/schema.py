from typing import Dict, List, Optional
import networkx as nx
from pydantic import BaseModel, Field


class SpatialMeta(BaseModel):
    """Decoupled layout/tactile metadata; never fed into GNN message passing."""

    x: Optional[float] = None
    y: Optional[float] = None
    layer: Optional[int] = None


class ConceptNode(BaseModel):
    concept_id: str = Field(..., min_length=1)
    labels: Dict[str, str] = Field(default_factory=dict)
    prerequisites: List[str] = Field(default_factory=list)
    spatial_meta: SpatialMeta = Field(default_factory=SpatialMeta)


def validate_prerequisite_dag(nodes: List[ConceptNode]) -> nx.DiGraph:
    graph = nx.DiGraph()
    node_ids = {n.concept_id for n in nodes}

    for node in nodes:
        graph.add_node(node.concept_id)

    for node in nodes:
        for prereq in node.prerequisites:
            if prereq not in node_ids:
                raise ValueError(f"Missing prerequisite '{prereq}' for '{node.concept_id}'")
            graph.add_edge(prereq, node.concept_id)

    if not nx.is_directed_acyclic_graph(graph):
        raise ValueError("Prerequisite graph contains a cycle; DAG invariant violated.")

    return graph
