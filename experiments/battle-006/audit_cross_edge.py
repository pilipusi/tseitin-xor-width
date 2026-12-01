"""Audit the triangle-free necessary condition against Battle 006 labels."""

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import json
from pathlib import Path


def shape(graph):
    edges = [tuple(sorted(edge)) for edge in graph["edges"]]
    adjacency = [set() for _ in range(graph["n"])]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    triangle_free = not any(adjacency[u] & adjacency[v] for u, v in edges)
    return edges, adjacency, triangle_free


def audit(graphs, outcomes):
    shapes = [shape(graph) for graph in graphs]
    groups = defaultdict(lambda: {"graphs": set(), "graphs_with_wins": set(),
                                 "trials": Counter(), "wins": Counter()})
    examples = {}
    for row in outcomes:
        gid, n, e1, e2, win = (int(row[field]) for field in ("graph_id", "n", "e1", "e2", "win"))
        graph = graphs[gid]
        if (n != graph["n"] or graph["width"] != 5 or not 0 <= e1 < e2 < len(graph["edges"])
                or win not in (0, 1)):
            raise ValueError(f"invalid row for graph {gid}")
        edges, adjacency, triangle_free = shapes[gid]
        first, second = edges[e1], edges[e2]
        category = "incident" if set(first) & set(second) else str(
            sum(v in adjacency[u] for u in first for v in second)
        )
        if win and (category in {"incident", "3", "4"} or (triangle_free and category == "0")):
            raise ValueError(f"theorem violation in graph {gid}, pair ({e1}, {e2})")
        key = (n, "triangle_free" if triangle_free else "has_triangle")
        group = groups[key]
        group["graphs"].add(gid)
        group["trials"][category] += 1
        group["wins"][category] += win
        if win:
            group["graphs_with_wins"].add(gid)
            examples.setdefault((key, category), [gid, e1, e2])

    return {
        "groups": [
            {
                "order": n,
                "graph_type": graph_type,
                "graph_count": len(group["graphs"]),
                "graphs_with_wins": len(group["graphs_with_wins"]),
                "trials_by_cross_edge_count": dict(sorted(group["trials"].items())),
                "wins_by_cross_edge_count": dict(sorted(group["wins"].items())),
                "first_wins": {category: example for (key, category), example in sorted(examples.items())
                               if key == (n, graph_type)},
            }
            for (n, graph_type), group in sorted(groups.items())
        ]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graphs", type=Path)
    parser.add_argument("outcomes", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    graphs = json.loads(args.graphs.read_text())
    opener = gzip.open if args.outcomes.suffix == '.gz' else open
    with opener(args.outcomes, 'rt', newline='') as source:
        result = audit(graphs, csv.DictReader(source))
    rendered = json.dumps(result, indent=2) + "\n"
    if args.output is None:
        print(rendered, end="")
    else:
        args.output.write_text(rendered)


if __name__ == "__main__":
    main()
