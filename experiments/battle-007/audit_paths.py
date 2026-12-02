"""Count open transport strips and the obstructions to the disjoint-strip lemma."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path


def edge(a, b):
    return (min(a, b), max(a, b))


def transport(graph):
    """Match the pair-to-pair exchanges in Battle 007's exact scanner."""
    edges = graph['edges']
    indices = {edge(a, b): i for i, (a, b) in enumerate(edges)}
    neighbors = [set() for _ in range(graph['n'])]
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)

    transitions = {}
    endpoints = {}
    for i, j in combinations(range(len(edges)), 2):
        rails = set(edges[i]) | set(edges[j])
        if len(rails) != 4:
            continue
        targets = {}
        for a in edges[i]:
            for b in edges[j]:
                if b not in neighbors[a]:
                    continue
                x, = neighbors[a] - {b, *edges[i]}
                y, = neighbors[b] - {a, *edges[j]}
                new_pair = edge(indices[edge(a, x)], indices[edge(b, y)])
                if new_pair in targets:
                    raise ValueError('distinct cross-edges give the same transport step')
                targets[new_pair] = {a, b}
        if targets:
            transitions[i, j] = targets
            endpoints[i, j] = rails
    return transitions, endpoints


def open_strips(transitions, endpoints):
    seen = set()
    for start, exits in transitions.items():
        if len(exits) != 1 or start in seen:
            continue
        cols = []
        previous, current = None, start
        seen.add(start)
        while onward := transitions[current].keys() - {previous}:
            nxt, = onward
            column = transitions[current][nxt]
            if current not in transitions[nxt] or nxt in seen:
                raise ValueError('transport path is asymmetric or revisits a pair')
            if column != endpoints[current] & endpoints[nxt]:
                raise ValueError('transport columns disagree with the rail endpoints')
            cols.append(column)
            previous, current = current, nxt
            seen.add(current)
        left = endpoints[start] - cols[0]
        right = endpoints[current] - cols[-1]
        if len(left) != 2 or len(right) != 2:
            raise ValueError('expected two outer rail endpoints at each end')
        yield cols, left, right


def audit(graphs):
    total = 0
    margins = Counter()
    joint = Counter()
    by_length = defaultdict(Counter)
    for graph in graphs:
        trans, endpoints = transport(graph)
        for columns, left, right in open_strips(trans, endpoints):
            total += 1
            strip = set.union(*columns)
            flags = []
            if len(strip) != 2 * len(columns):
                flags.append('repeated_column_vertex')
            if (left | right) & strip:
                flags.append('terminal_endpoint_in_strip')
            if (left & right) - strip:
                flags.append('repeated_outside_endpoint')
            margins.update(flags)
            category = '+'.join(flags) if flags else 'disjoint_strip_and_endpoints'
            joint[category] += 1
            by_length[len(columns)][category] += 1
    clean = joint['disjoint_strip_and_endpoints']
    return {'graphs': len(graphs), 'path_components': total, 'disjoint_strip_paths': clean,
            'exceptional_paths': total - clean, 'exception_margins': dict(margins),
            'disjoint_categories': dict(sorted(joint.items())),
            'categories_by_column_count': {length: dict(sorted(hist.items()))
                                           for length, hist in sorted(by_length.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graphs', type=Path)
    config = parser.parse_args()
    print(json.dumps(audit(json.loads(config.graphs.read_text())), indent=2))


if __name__ == '__main__':
    main()
