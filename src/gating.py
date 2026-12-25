from typing import Iterable, List, Set
import networkx as nx


def eligible_next_concepts(
    dag: nx.DiGraph,
    mastered_concepts: Iterable[str],
) -> List[str]:
    """Return non-mastered concepts whose prerequisite DAG predecessors are all mastered."""
    mastered: Set[str] = set(mastered_concepts)
    eligible: List[str] = []

    for node in nx.topological_sort(dag):
        if node in mastered:
            continue
        prereqs = set(dag.predecessors(node))
        if prereqs.issubset(mastered):
            eligible.append(node)

    return eligible