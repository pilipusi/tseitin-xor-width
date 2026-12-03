"""A local baseline based on the square around a pair of ladder rails."""

from collections import defaultdict


def square_screen(edges):
    """Return local square predictions and whether each vertex lies in two squares.

    Edges are identified by their input positions. On cubic graphs each edge
    examines at most four choices of the other two edges incident to its ends.
    """
    edges = [tuple(edge) for edge in edges]
    neighbors = defaultdict(dict)
    for edge_id, (u, v) in enumerate(edges):
        if u == v or v in neighbors[u]:
            raise ValueError("the graph must be simple")
        neighbors[u][v] = neighbors[v][u] = edge_id

    counts = [0] * len(edges)
    vertex_counts = dict.fromkeys(neighbors, 0)
    opposites = []
    for base, (u, v) in enumerate(edges):
        # Count each square only from its smallest edge ID. The two diagonal
        # tests exclude squares with chords even outside the triangle-free suite.
        for x, ux in neighbors[u].items():
            if ux <= base or x in neighbors[v]:
                continue
            for y, vy in neighbors[v].items():
                if vy <= base or y in neighbors[u]:
                    continue
                xy = neighbors[x].get(y)
                if xy is None or xy <= base:
                    continue
                for edge_id in (base, ux, vy, xy):
                    counts[edge_id] += 1
                for vertex in (u, v, x, y):
                    vertex_counts[vertex] += 1
                opposites.append((base, xy))
                opposites.append((min(ux, vy), max(ux, vy)))

    candidates = {(a, b) for a, b in opposites if counts[a] == counts[b] == 1}
    uniform = bool(vertex_counts) and all(count == 2 for count in vertex_counts.values())
    return candidates, uniform
