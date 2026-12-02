"""Audit the overlapping terminal paths in a triangle-free cubic graph corpus."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def edge(a, b):
    return tuple(sorted((a, b)))


def graph_neighbors(vertices, edges):
    neighbors = {vertex: set() for vertex in vertices}
    for a, b in edges:
        assert a != b and b not in neighbors[a]
        neighbors[a].add(b)
        neighbors[b].add(a)
    assert all(len(adjacent) == 3 for adjacent in neighbors.values())
    assert all(not (neighbors[a] & neighbors[b]) for a, b in edges)

    reachable = set()
    stack = [next(iter(neighbors))]
    while stack:
        vertex = stack.pop()
        if vertex not in reachable:
            reachable.add(vertex)
            stack.extend(neighbors[vertex] - reachable)
    assert reachable == set(neighbors)
    return neighbors


def transport_paths(edges, neighbors):
    transitions = {}
    for left, right in combinations(edges, 2):
        cross_edges = [(a, b) for a in left for b in right if b in neighbors[a]]
        if set(left) & set(right) or not cross_edges:
            continue
        pair = tuple(sorted((left, right)))
        adjacent = {}
        for a, b in cross_edges:
            x, = neighbors[a] - set(left) - {b}
            y, = neighbors[b] - set(right) - {a}
            destination = tuple(sorted((edge(a, x), edge(b, y))))
            assert destination not in adjacent
            adjacent[destination] = {a, b}
        assert len(adjacent) <= 2
        transitions[pair] = adjacent

    seen = set()
    for start, exits in transitions.items():
        if len(exits) != 1 or start in seen:
            continue
        previous, current = None, start
        columns = []
        while onward := transitions[current].keys() - {previous}:
            seen.add(current)
            next_pair, = onward
            assert current in transitions[next_pair] and next_pair not in seen
            columns.append(transitions[current][next_pair])
            previous, current = current, next_pair
        seen.add(current)
        yield columns, start, current


def boundary(region, neighbors):
    return {edge(a, b) for a in region for b in neighbors[a] - region}


def endpoints(region, neighbors):
    return [b for a in region for b in neighbors[a] - region]


def absorb(region, vertices, neighbors):
    region = region.copy()
    for vertex in vertices:
        cut = boundary(region, neighbors)
        incident = {edge(vertex, b) for b in neighbors[vertex]}
        assert vertex not in region and cut & incident and len(cut | incident) <= 5
        region.add(vertex)
    return region


def initial_marker(columns, left, right, neighbors):
    region = set.union(*columns)
    assert len(region) == 2 * len(columns)
    overlap = set(left) & set(right)
    ends = [b for a, b in (*left, *right) if a in region and b not in region]
    ends += [a for a, b in (*left, *right) if b in region and a not in region]
    cut = set(left) ^ set(right)
    assert cut == boundary(region, neighbors)
    multiplicity = Counter(ends)
    if overlap:
        assert len(overlap) == 1 and len(ends) == 2
        return "shared rail", region

    repeats = sorted(b for b, count in multiplicity.items() if count == 2)
    assert len(ends) == 4 and max(multiplicity.values()) <= 2
    if not repeats:
        return "disjoint", region
    region = absorb(region, repeats, neighbors)
    ends = endpoints(region, neighbors)
    if len(repeats) == 1:
        assert len(ends) == len(set(ends)) == 3
        return "one repeated endpoint", region
    assert len(ends) == 2
    return "two repeated endpoints", region


def reductions(region, neighbors):
    ends = sorted(endpoints(region, neighbors))
    if len(ends) == 1:
        return [("unary", ends, 2)]
    if len(ends) == 2:
        u, v = ends
        if u == v:
            return [("binary repeated", [u], 1)]
        if v in neighbors[u]:
            return [("binary adjacent", [u, v], 2)]
        common = sorted((neighbors[u] & neighbors[v]) - region)
        if not common:
            return []
        steps = []
        for w in common:
            grown = region | {u, v, w}
            new_ends = endpoints(grown, neighbors)
            assert len(new_ends) == 3
            duplicates = [b for b, count in Counter(new_ends).items() if count > 1]
            if duplicates:
                x, = duplicates
                assert new_ends.count(x) == 2
                steps.append(("binary common and repeated", [u, v, w, x], 2))
            else:
                steps.append(("binary common and distinct", [u, v, w], 3))
        return steps

    assert len(ends) == len(set(ends)) == 3
    inner_edges = [(u, v) for u, v in combinations(ends, 2) if v in neighbors[u]]
    if not inner_edges:
        return []
    if len(inner_edges) == 1:
        u, v = inner_edges[0]
        return [("ternary one edge", [u, v], 3)]
    assert len(inner_edges) == 2
    middle, = set(inner_edges[0]) & set(inner_edges[1])
    return [("ternary two edges", [middle, *(set(ends) - {middle})], 2)]


def terminal_residual(region, neighbors):
    exterior = set(neighbors) - region
    edges = [(a, b) for a in exterior for b in neighbors[a] & exterior if a < b]
    ends = sorted(endpoints(region, neighbors))
    if len(ends) == 2:
        u, v = ends
        edges.append(edge(u, v))
        kind = "binary smoothing"
    else:
        assert len(ends) == 3
        exterior.add(-1)
        edges.extend((-1, end) for end in ends)
        kind = "ternary proxy"
    graph_neighbors(exterior, edges)
    return kind, len(exterior)


def audit_reductions(initial, neighbors):
    branch_counts = Counter()
    terminals = set()
    pending = [(initial, 0)]
    while pending:
        region, depth = pending.pop()
        steps = reductions(region, neighbors)
        if not steps:
            terminals.add(terminal_residual(region, neighbors))
            continue
        for rule, vertices, expected_arity in steps:
            next_region = absorb(region, vertices, neighbors)
            ends = endpoints(next_region, neighbors)
            assert len(ends) == expected_arity
            assert len(ends) < 3 or len(set(ends)) == 3
            branch_counts[rule] += 1
            pending.append((next_region, depth + 1))
    assert terminals

    region = initial
    depth = 0
    while steps := reductions(region, neighbors):
        _, vertices, _ = steps[0]
        region = absorb(region, vertices, neighbors)
        depth += 1
    kind, order = terminal_residual(region, neighbors)
    return kind, order, depth, branch_counts


def audit(graphs):
    initial_counts = Counter()
    initial_arities = Counter()
    path_kinds = Counter()
    terminal_orders = Counter()
    step_counts = Counter()
    branch_counts = Counter()
    for graph in graphs:
        edges = [edge(*pair) for pair in graph["edges"]]
        neighbors = graph_neighbors(range(graph["n"]), edges)
        for columns, left, right in transport_paths(edges, neighbors):
            category, initial = initial_marker(columns, left, right, neighbors)
            initial_counts[category] += 1
            if category == "disjoint":
                continue
            initial_arities[f"{category}, arity {len(boundary(initial, neighbors))}"] += 1
            kind, order, depth, counts = audit_reductions(initial, neighbors)
            path_kinds[f"{category} → {kind}"] += 1
            terminal_orders[order] += 1
            step_counts[depth] += 1
            branch_counts.update(counts)
    total = sum(initial_counts.values())
    return {
        "graphs": len(graphs),
        "paths": total,
        "exceptional_paths": total - initial_counts["disjoint"],
        "path_categories": dict(sorted(initial_counts.items())),
        "initial_markers": dict(sorted(initial_arities.items())),
        "terminal_types_by_path_category": dict(sorted(path_kinds.items())),
        "terminal_orders": dict(sorted(terminal_orders.items())),
        "reduction_depths": dict(sorted(step_counts.items())),
        "steps_across_all_branches": dict(sorted(branch_counts.items())),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graphs", type=Path)
    args = parser.parse_args()
    print(json.dumps(audit(json.loads(args.graphs.read_text())), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
