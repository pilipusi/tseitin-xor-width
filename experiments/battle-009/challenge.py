"""Generate labeled test cases. Pass only edges to the search algorithm."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from itertools import combinations
import json


@dataclass
class Case:
    case_id: str
    family: str
    edges: tuple
    expected_pairs: frozenset
    square_histogram: dict


def edge(u, v):
    return (min(u, v), max(u, v))


def permutation(size, key):
    # Hash sorting specifies the same permutation across Python versions.
    return sorted(range(size), key=lambda i: (sha256(f"{key}/{i}".encode()).digest(), i))


def square_counts(order, edges):
    """Validate the input class and count the four-cycles through each vertex."""
    adj = [set() for _ in range(order)]
    for u, v in edges:
        if u == v or v in adj[u]:
            raise ValueError("loops and duplicate edges are forbidden")
        adj[u].add(v)
        adj[v].add(u)
    if any(len(row) != 3 for row in adj) or any(adj[u] & adj[v] for u, v in edges):
        raise ValueError("expected a triangle-free cubic graph")
    visited = {0}
    stack = [0]
    while stack:
        new = adj[stack.pop()] - visited
        visited.update(new)
        stack.extend(new)
    if len(visited) != order:
        raise ValueError("graph must be connected")
    return [sum(len(adj[x] & adj[y]) - 1 for x, y in combinations(row, 2)) for row in adj]


def blinded_case(order, seed, family, graph, winning_rails, squares_per_vertex=2):
    key = f"battle-009/{seed}/{order}/{family}"
    labels = permutation(order, key + "/vertex")
    original = sorted(graph)
    shuffled = permutation(len(original), key + "/edge")
    ids = {original[j]: i for i, j in enumerate(shuffled)}
    edges = tuple(edge(labels[original[j][0]], labels[original[j][1]]) for j in shuffled)
    histogram = dict(sorted(Counter(square_counts(order, edges)).items()))
    expected = frozenset(edge(ids[a], ids[b]) for a, b in winning_rails)
    if bool(expected) != (histogram == {squares_per_vertex: order}):
        raise ValueError("square counts inconsistent with the benchmark construction")
    public_bytes = json.dumps(edges, separators=(",", ":")).encode()
    case_id = sha256(public_bytes).hexdigest()[:16]
    return Case(case_id, family, edges, expected, histogram)


def make_cases(order, seed=9009):
    """One blinded example of each family. Edge IDs index case.edges from zero."""
    if order < 20 or order % 2:
        raise ValueError("use an even order of at least 20")
    m = order // 2
    cases = []
    for twist in (False, True):
        rungs = [edge(i, m + i) for i in range(m)]
        rails = [(edge(i, i + 1), edge(m + i, m + i + 1)) for i in range(m - 1)]
        if twist:
            rails.append((edge(m - 1, m), edge(2 * m - 1, 0)))
        else:
            rails.append((edge(m - 1, 0), edge(2 * m - 1, m)))
        base = set(rungs)
        for a, b in rails:
            base.update((a, b))
        for switched in (False, True):
            family = "mobius" if twist else "prism"
            graph = base.copy()
            if switched:
                if twist:
                    graph.difference_update((rungs[0], rails[4][0]))
                    graph.update((edge(0, 4), edge(m, 5)))
                    family += "-rung-rail-switch"
                else:
                    graph.difference_update((rungs[0], rungs[4]))
                    graph.update((edge(0, m + 4), edge(m, 4)))
                    family += "-rung-rung-switch"

            cases.append(blinded_case(order, seed, family, graph, () if switched else rails))
    return sorted(cases, key=lambda case: case.case_id)


def small_cases(seed=9009):
    """K3,3 and the cube admit several different choices of ladder rungs."""
    complete = [edge(u, v) for u in range(3) for v in range(3, 6)]
    disjoint = [(a, b) for a, b in combinations(complete, 2) if not (set(a) & set(b))]
    k33 = blinded_case(6, seed, "k33", complete, disjoint, squares_per_vertex=6)

    directions = (1, 2, 4)
    cube = {edge(v, v ^ d) for v in range(8) for d in directions}
    opposite = []
    for x, y in combinations(directions, 2):
        for v in range(8):
            if v & (x | y):
                continue
            diagonal = v ^ x ^ y
            opposite.append((edge(v, v ^ x), edge(v ^ y, diagonal)))
            opposite.append((edge(v, v ^ y), edge(v ^ x, diagonal)))
    q3 = blinded_case(8, seed, "cube", cube, opposite, squares_per_vertex=3)
    return sorted([k33, q3], key=lambda case: case.case_id)


def random_control(order, seed=9009):
    """A Hamilton cycle plus a seeded perfect matching, conditioned on a square defect."""
    if order < 20 or order % 2:
        raise ValueError("use an even order of at least 20")
    cycle = {edge(i, (i + 1) % order) for i in range(order)}
    for attempt in range(1024):
        sequence = permutation(order, f"battle-009/{seed}/{order}/control/{attempt}")
        chords = [edge(u, v) for u, v in zip(sequence[::2], sequence[1::2])]
        # Distance one duplicates a cycle edge. Distance two creates a triangle.
        # A triangle cannot contain two disjoint chords.
        if any(min(v - u, order - v + u) < 3 for u, v in chords):
            continue
        graph = cycle.union(chords)
        if any(count != 2 for count in square_counts(order, graph)):
            return blinded_case(order, seed, "hamiltonian-matching-control", graph, ())
    raise ValueError("no qualifying control in 1024 deterministic matching draws")
