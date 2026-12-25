from typing import Iterable, List, Set
import networkx as nx


def build_learning_path(
    dag: nx.DiGraph,
    target_concept: str,
    mastered_concepts: Iterable[str] = (),
) -> List[str]:
    if target_concept not in dag:
        raise ValueError(f"Unknown target concept: {target_concept}")

    mastered: Set[str] = set(mastered_concepts)
    needed: Set[str] = (nx.ancestors(dag, target_concept) | {target_concept}) - mastered
    subgraph = dag.subgraph(needed)
    return list(nx.lexicographical_topological_sort(subgraph))