"""Check census coverage and replay a deterministic Python differential sample."""

import argparse
from collections import defaultdict
import csv
from itertools import combinations
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
bit_count = getattr(int, "bit_count", lambda mask: bin(mask).count("1"))


def parity_refutes(graph, pair):
    n, edges = graph["n"], graph["edges"]
    stars = [0] * n
    for k, (u, v) in enumerate(edges):
        stars[u] ^= 1 << k
        stars[v] ^= 1 << k
    a, b = pair
    supports = [*stars, (1 << a) | (1 << b) | (1 << len(edges))]
    reachable = [(1 << i, support) for i, support in enumerate(supports)]
    known = {labels for labels, _ in reachable}
    all_vertices = (1 << n) - 1
    for i, (a_labels, a_support) in enumerate(reachable):
        for j in range(i):
            b_labels, b_support = reachable[j]
            if a_support & b_support and bit_count(a_support | b_support) <= 5:
                joined_labels = a_labels ^ b_labels
                if joined_labels == all_vertices:
                    return True
                if joined_labels not in known:
                    joined_support = a_support ^ b_support
                    known.add(joined_labels)
                    reachable.append((joined_labels, joined_support))
    return False


def sample_ids(width_five):
    orders = defaultdict(list)
    for graph_id, g in width_five:
        orders[g["n"]].append(graph_id)
    selected = set()
    for ids in orders.values():
        selected.update([ids[0], ids[len(ids) // 2], ids[-1]])
    return selected


def audit(graphs, data, replay):
    width_five = [(index, graph) for index, graph in enumerate(graphs) if graph["width"] == 5]
    sampled = sample_ids(width_five) if replay else set()
    orders = defaultdict(lambda: {"graphs": 0, "trials": 0, "wins": 0, "graphs_with_wins": 0})
    differential = 0
    if next(data) != ["graph_id", "n", "e1", "e2", "win"]:
        raise ValueError("Unexpected census header")
    for graph_id, graph in width_five:
        n, edges = graph["n"], graph["edges"]
        graph_wins = 0
        order_stats = orders[n]
        order_stats["graphs"] += 1
        for a, b in combinations(range(len(edges)), 2):
            row = tuple(map(int, next(data)))
            if row[:4] != (graph_id, n, a, b) or row[4] not in (0, 1):
                raise ValueError(f"Unexpected label row {row}")
            win = bool(row[4])
            if win and (set(edges[a]) & set(edges[b])):
                raise ValueError(f"Incident pair {a,b} won at graph {graph_id}")
            graph_wins += win
            order_stats["trials"] += 1
            if graph_id in sampled:
                differential += 1
                if parity_refutes(graph, (a, b)) != win:
                    raise ValueError(f"Python differential disagreement at graph {graph_id}, pair {a,b}")
        order_stats["wins"] += graph_wins
        order_stats["graphs_with_wins"] += graph_wins > 0
    if next(data, None) is not None:
        raise ValueError("Census has extra rows")
    return {"by_order": dict(orders), "differential_graphs": len(sampled),
            "differential_pairs": differential}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graphs", type=Path, default=HERE / "cubic_4_to_16_widths.json")
    parser.add_argument("--input", type=Path, default=HERE / "outcomes.csv")
    parser.add_argument("--coverage-only", action="store_true")
    args = parser.parse_args()
    graphs = json.loads(args.graphs.read_text())
    with args.input.open(newline="") as source:
        print(json.dumps(audit(graphs, csv.reader(source), not args.coverage_only), indent=2))


if __name__ == "__main__":
    main()
