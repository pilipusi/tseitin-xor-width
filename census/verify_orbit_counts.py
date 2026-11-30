"""Regenerate the dodecahedral edge action and check the Burnside census."""

from collections import Counter, deque
from functools import lru_cache
from pathlib import Path


def edge_actions(vertex_count, edges):
    adjacency = [set() for _ in range(vertex_count)]
    for a, b in edges:
        adjacency[a].add(b)
        adjacency[b].add(a)
    distances = []
    for source in range(vertex_count):
        distance = {source: 0}
        queue = deque([source])
        while queue:
            a = queue.popleft()
            for b in adjacency[a] - distance.keys():
                distance[b] = distance[a] + 1
                queue.append(b)
        distances.append(distance)
    edge_index = {edge: i for i, edge in enumerate(edges)}
    image = {}
    unused = set(range(vertex_count))

    def search(remaining):
        if not remaining:
            yield tuple(edge_index[tuple(sorted((image[a], image[b])))] for a, b in edges)
            return
        a = max(remaining, key=lambda v: (len(adjacency[v] & image.keys()), -v))
        for b in sorted(unused):
            if any(distances[a][x] != distances[b][y] for x, y in image.items()):
                continue
            image[a] = b
            unused.remove(b)
            yield from search(remaining - {a})
            unused.add(b)
            del image[a]

    return set(search(set(range(vertex_count))))


def cycle_type(permutation):
    unused = set(range(len(permutation)))
    sizes = Counter()
    while unused:
        v = min(unused)
        size = 0
        while v in unused:
            unused.remove(v)
            v = permutation[v]
            size += 1
        sizes[size] += 1
    return sizes


@lru_cache(maxsize=None)
def fixed_of_same_length(length, cycles, pairs):
    if pairs < 0:
        return 0
    if cycles == 0:
        return int(pairs == 0)
    count = fixed_of_same_length(length, cycles - 1, pairs)
    if length % 2 == 0:
        count += fixed_of_same_length(length, cycles - 1, pairs - length // 2)
    if cycles >= 2:
        count += (cycles - 1) * length * fixed_of_same_length(length, cycles - 2, pairs - length)
    return count


def fixed_counts(permutation, limit):
    counts = [1] + [0] * limit
    for length, cycles in cycle_type(permutation).items():
        counts = [sum(counts[k - j] * fixed_of_same_length(length, cycles, j) for j in range(k + 1))
                  for k in range(limit + 1)]
    return counts


def main():
    path = Path(__file__).resolve().parent / 'graph.txt'
    n, m, *entries = map(int, path.read_text().split())
    edges = list(zip(entries[:2 * m:2], entries[1:2 * m:2]))
    group_size, *table = entries[2 * m:]
    actions = edge_actions(n, edges)
    supplied = {tuple(table[j:j + m]) for j in range(0, len(table), m)}
    if len(actions) != group_size or len(table) != group_size * m or supplied != actions:
        raise ValueError('incorrect automorphism table')
    totals = [sum(counts) for counts in zip(*(fixed_counts(p, 5) for p in actions))]
    orbits, remainders = zip(*(divmod(total, group_size) for total in totals))
    if any(remainders) or orbits[:5] != (1, 8, 763, 75055, 5128864):
        raise ValueError('incorrect Burnside counts')
    for k, count in enumerate(orbits):
        print(f'k={k}: {count:,} matching orbits')


if __name__ == '__main__':
    main()
