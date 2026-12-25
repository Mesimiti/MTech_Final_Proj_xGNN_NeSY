from typing import Dict, List, Tuple
import networkx as nx


def export_coo_edge_index(dag: nx.DiGraph) -> Tuple[Dict[str, int], List[Tuple[int, int]]]:
    ordered_nodes = sorted(dag.nodes())
    node_to_idx = {node_id: idx for idx, node_id in enumerate(ordered_nodes)}
    edge_index = [
        (node_to_idx[src], node_to_idx[dst])
        for src, dst in sorted(dag.edges())
    ]
    return node_to_idx, edge_index