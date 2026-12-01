"""Identify which triangle-free graphs and rail pairs won the census."""

import argparse
from collections import defaultdict, deque
import csv
import gzip
import json
from pathlib import Path

from audit_cross_edge import shape


def ladder(columns, twisted):
    edge = lambda a, b: tuple(sorted((a, b)))
    edges = [(i, columns + i) for i in range(columns)]
    edges += [(i, i + 1) for i in range(columns - 1)]
    edges += [(columns + i, columns + i + 1) for i in range(columns - 1)]
    if twisted:
        edges += [edge(columns - 1, columns), edge(2 * columns - 1, 0)]
    else:
        edges += [edge(columns - 1, 0), edge(2 * columns - 1, columns)]
    return shape({"n": 2 * columns, "edges": edges})[1]


def distances(adjacency):
    all_distances = []
    for start in range(len(adjacency)):
        distance = [-1] * len(adjacency)
        distance[start] = 0
        queue = deque([start])
        while queue:
            u = queue.popleft()
            for v in adjacency[u]:
                if distance[v] < 0:
                    distance[v] = distance[u] + 1
                    queue.append(v)
        all_distances.append(distance)
    return all_distances


def isomorphisms(first, second):
    n = len(first)
    first_distances, second_distances = distances(first), distances(second)
    signatures = [sorted(row) for row in second_distances]
    possible = [[u for u in range(n) if signatures[u] == sorted(row)]
                for row in first_distances]
    mapped = {}
    free = set(range(n))

    def extend():
        if len(mapped) == n:
            yield tuple(mapped[i] for i in range(n))
            return
        a = min((a for a in range(n) if a not in mapped),
                key=lambda a: (len(possible[a]), -len(first[a] & mapped.keys()), a))
        for b in possible[a]:
            if b in free and all(first_distances[a][u] == second_distances[b][v]
                                 for u, v in mapped.items()):
                mapped[a] = b
                free.remove(b)
                yield from extend()
                free.add(b)
                del mapped[a]

    yield from extend()


def audit(graphs, outcomes):
    shapes = [shape(graph) for graph in graphs]
    wins = defaultdict(set)
    seen = set()
    for row in outcomes:
        gid = int(row["graph_id"])
        if not shapes[gid][2]:
            continue
        seen.add(gid)
        if int(row["win"]):
            wins[gid].add((int(row["e1"]), int(row["e2"])))

    details = []
    for gid in sorted(seen):
        graph = graphs[gid]
        n = graph["n"]
        columns = n // 2
        edges, adjacency, _ = shapes[gid]
        edge_index = {edge: i for i, edge in enumerate(edges)}
        matches = []
        predicted = set()
        for twisted in (False, True):
            maps = list(isomorphisms(ladder(columns, twisted), adjacency))
            if not maps:
                continue
            matches.append({
                "family": "Mobius ladder" if twisted else "prism",
                "one_isomorphism": maps[0],
                "isomorphism_count": len(maps),
            })
            for mapping in maps:
                rail_one = tuple(sorted((mapping[0], mapping[1])))
                rail_two = tuple(sorted((mapping[columns], mapping[columns + 1])))
                predicted.add(tuple(sorted((edge_index[rail_one], edge_index[rail_two]))))
        observed = wins.get(gid, set())
        if predicted != observed:
            raise ValueError(f"graph {gid} had {len(observed)} wins versus {len(predicted)} predicted")
        if matches:
            details.append({"graph_id": gid, "order": n, "families": matches,
                            "winning_pairs": sorted(observed)})
    return {"triangle_free_graphs": len(seen), "matching_graphs": details}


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
