"""Generate circular ladders and their triangle-free one-switch neighbors."""

from itertools import combinations
import json
from pathlib import Path
import sys


def edge(a, b):
    return (min(a, b), max(a, b))


def ladder(n, twist):
    m = n // 2
    edges = {(i, m + i) for i in range(m)}
    edges |= {(i, i + 1) for i in range(m - 1)} | {(m + i, m + i + 1) for i in range(m - 1)}
    edges |= ({(m - 1, m), (0, 2 * m - 1)} if twist else {(0, m - 1), (m, 2 * m - 1)})
    return frozenset(edges)


def connected_triangle_free(n, edges):
    neighbors = [set() for _ in range(n)]
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    if any(neighbors[a] & neighbors[b] for a, b in edges):
        return False
    seen = {0}
    queue = [0]
    for a in queue:
        unseen = neighbors[a] - seen
        queue.extend(unseen)
        seen.update(unseen)
    return len(seen) == n


def switch_neighbors(n, base):
    for (a, b), (c, d) in combinations(sorted(base), 2):
        if len({a, b, c, d}) != 4:
            continue
        remaining = base - {(a, b), (c, d)}
        for first, second in [(edge(a, c), edge(b, d)), (edge(a, d), edge(b, c))]:
            if first in remaining or second in remaining:
                continue
            candidate = remaining | {first, second}
            if connected_triangle_free(n, candidate):
                yield candidate


def main():
    graphs = []
    for n in range(18, 41, 2):
        bases = [ladder(n, twist) for twist in (False, True)]
        candidates = {g for base in bases for g in switch_neighbors(n, base)}
        candidates.update(bases)
        for edges in sorted(tuple(sorted(g)) for g in candidates):
            graphs.append({'n': n, 'edges': edges})
    Path(sys.argv[1]).write_text(json.dumps(graphs, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    main()
