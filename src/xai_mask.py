from typing import Dict, Iterable, List, Set, Tuple
import networkx as nx


def build_prerequisite_explanation_mask(
    dag: nx.DiGraph,
    target_concept: str,
    mastered_concepts: Iterable[str],
    edge_index: List[Tuple[int, int]],
    node_to_idx: Dict[str, int],
) -> Dict[str, object]:
    if target_concept not in dag:
        raise ValueError(f"Unknown target concept: {target_concept}")

    mastered: Set[str] = set(mastered_concepts)
    ancestors: Set[str] = nx.ancestors(dag, target_concept)
    missing: List[str] = sorted(ancestors - mastered)
    idx_to_node = {idx: node for node, idx in node_to_idx.items()}

    relevant_nodes = set(missing) | {target_concept}
    edge_mask: List[int] = [
        1
        if (idx_to_node[src] in relevant_nodes and idx_to_node[dst] in relevant_nodes)
        else 0
        for src, dst in edge_index
    ]

    return {
        "target_concept": target_concept,
        "missing_prerequisites": missing,
        "edge_mask": edge_mask,
    }