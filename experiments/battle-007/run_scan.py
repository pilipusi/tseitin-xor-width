"""Run exact width checks and classify transport components on triangle-free graphs."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path
import subprocess

from switches import edge, ladder


def adjacency(n, edges):
    result = [set() for _ in range(n)]
    for a, b in edges:
        result[a].add(b)
        result[b].add(a)
    return result


def distance_rows(graph):
    rows = []
    for a in range(len(graph)):
        distance = {a: 0}
        queue = [a]
        for b in queue:
            for c in graph[b]:
                if c not in distance:
                    distance[c] = distance[b] + 1
                    queue.append(c)
        rows.append(distance)
    return rows


def isomorphic(first, second):
    n = len(first)
    left, right = distance_rows(first), distance_rows(second)
    signatures = [sorted(row.values()) for row in right]
    options = [tuple(i for i in range(n) if signatures[i] == sorted(row.values())) for row in left]
    mapped = {}
    used = set()

    def search():
        if len(mapped) == n:
            return True
        a = min((i for i in range(n) if i not in mapped),
                key=lambda i: (len(options[i]), -len(first[i] & mapped.keys()), i))
        for b in options[a]:
            if b in used or any(left[a][x] != right[b][y] for x, y in mapped.items()):
                continue
            mapped[a] = b
            used.add(b)
            if search():
                return True
            del mapped[a]
            used.remove(b)
        return False

    return search()


def transport(edges, neighbors):
    indices = {edge(a, b): j for j, (a, b) in enumerate(edges)}
    transitions = {}
    for i, j in combinations(range(len(edges)), 2):
        e, f = edges[i], edges[j]
        if len(set(e) | set(f)) != 4:
            continue
        others = set()
        for a in e:
            for b in f:
                if b not in neighbors[a]:
                    continue
                first, = neighbors[a] - {b, e[1 - e.index(a)]}
                second, = neighbors[b] - {a, f[1 - f.index(b)]}
                others.add(edge(indices[edge(a, first)], indices[edge(b, second)]))
        if others:
            transitions[i, j] = others
    unseen = set(transitions)
    cyclic = set()
    components = []
    while unseen:
        p = unseen.pop()
        queue = [p]
        for q in queue:
            for sibling in transitions[q]:
                if q not in transitions[sibling]:
                    raise RuntimeError('transport relation is not symmetric')
                if sibling in unseen:
                    unseen.remove(sibling)
                    queue.append(sibling)
        cycle = all(len(transitions[q]) == 2 for q in queue)
        if cycle:
            cyclic.update(queue)
        components.append((cycle, queue))
    return transitions, components, cyclic


def encode(graphs):
    encoded = []
    for i, graph in enumerate(graphs):
        encoded.append(f'{i} {graph["n"]} {len(graph["edges"])}')
        encoded.extend(f'{a} {b}' for a, b in graph['edges'])
    return '\n'.join(encoded) + '\n'


def scan(graphs, executable):
    result = subprocess.run([executable.resolve()], input=encode(graphs), text=True,
                            stdout=subprocess.PIPE, check=True)
    return [tuple(map(int, line.split())) for line in result.stdout.splitlines()]


def summarize(graphs, lines):
    if len(lines) != len(graphs):
        raise RuntimeError('incomplete scanner output')
    counts = defaultdict(Counter)
    positive = []
    for i, (graph, line) in enumerate(zip(graphs, lines)):
        j, baseline_five, trials, *pairs = line
        if j != i or not 0 <= baseline_five <= 1 or len(pairs) % 2:
            raise RuntimeError(f'malformed scanner output at graph {i}')
        n, edges = graph['n'], graph['edges']
        neighbors = adjacency(n, edges)
        transitions, components, cyclic = transport(edges, neighbors)
        if len(transitions) != trials:
            raise RuntimeError(f'disagreement on pair filter at graph {i}')
        winners = set(zip(pairs[::2], pairs[1::2]))
        if not winners <= transitions.keys():
            raise RuntimeError(f'invalid winning pair on graph {i}')
        if any(bool(winners & set(component)) != (set(component) <= winners)
               for _, component in components):
            raise RuntimeError(f'winning status differed along transport at graph {i}')
        row = counts[n]
        row.update(graphs=1, baseline_width_five=baseline_five, tested_pairs=trials,
                   wins=len(winners), path_components=sum(not cycle for cycle, _ in components),
                   cycle_components=sum(cycle for cycle, _ in components),
                   winning_path_pairs=len(winners - cyclic), cycle_pairs_without_win=len(cyclic - winners),
                   winning_graphs=bool(winners))
        if winners:
            kind = next((name for twist, name in [(False, 'prism'), (True, 'Mobius ladder')]
                         if isomorphic(neighbors, adjacency(n, ladder(n, twist)))), 'other')
            row['nonladder_winning_graphs'] += kind == 'other'
            positive.append({'id': i, 'n': n, 'kind': kind, 'pairs': [list(pair) for pair in sorted(winners)], 'edges': edges,
                             'baseline_width_five': bool(baseline_five)})
    return {'by_order': {str(n): dict(row) for n, row in sorted(counts.items())}, 'witnesses': positive}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graphs', type=Path)
    parser.add_argument('executable', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    graphs = json.loads(args.graphs.read_text())
    result = summarize(graphs, scan(graphs, args.executable))
    args.out.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result['by_order'], indent=2))


if __name__ == '__main__':
    main()
