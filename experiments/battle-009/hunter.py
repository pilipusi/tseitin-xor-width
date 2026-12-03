"""Find every single XOR pair that reaches width four, using Battle 008."""

from collections import defaultdict


def graph_stars(edges):
    """Validate a sequence of edges and return neighbor -> edge ID maps."""
    stars = defaultdict(dict)
    for edge_id, (u, v) in enumerate(edges):
        if u == v or v in stars[u]:
            raise ValueError("the graph must be simple")
        stars[u][v] = edge_id
        stars[v][u] = edge_id

    if not stars or any(len(star) != 3 for star in stars.values()):
        raise ValueError("the graph must be nonempty and cubic")
    if any(stars[u].keys() & stars[v].keys() for u, v in edges):
        raise ValueError("the graph must be triangle-free")

    start = next(iter(stars))
    seen = {start}
    stack = [start]
    while stack:
        for neighbor in stars[stack.pop()]:
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append(neighbor)
    if len(seen) != len(stars):
        raise ValueError("the graph must be connected")
    return stars


def _pair(a, b):
    return (a, b) if a < b else (b, a)


def hunt(edges):
    """Return all winning edge-ID pairs and all cyclic strips that certify them.

    Edge IDs are zero-based positions in edges. At step t, rungs[t] takes
    pairs[t] to pairs[(t+1) % len(pairs)]. Each cycle gives a construction
    for every odd total charge. The ordering depends only on the input.
    """
    edges = [tuple(edge) for edge in edges]
    stars = graph_stars(edges)

    # A rung has two other edges at either end. Its four rail choices give
    # two reversible exchanges. Every eligible pair has one or two rungs.
    routes = defaultdict(list)
    for rung, (u, v) in enumerate(edges):
        a, b = (i for i in stars[u].values() if i != rung)
        c, d = (i for i in stars[v].values() if i != rung)
        for first, second in ((_pair(a, c), _pair(b, d)),
                              (_pair(a, d), _pair(b, c))):
            routes[first].append((second, rung))
            routes[second].append((first, rung))

    # Flood every path from its endpoints. The remaining components are cycles.
    visited = {p for p, exits in routes.items() if len(exits) == 1}
    stack = list(visited)
    while stack:
        for neighbor, _ in routes[stack.pop()]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    cycles = []
    # Each rail meets at most eight eligible partners (four possible rungs,
    # two choices across each). These buckets keep lexicographic output linear.
    partners = [[] for _ in edges]
    for start in routes:
        if start in visited:
            continue
        previous, current = None, start
        pairs, rungs = [], []
        while current not in visited:
            visited.add(current)
            a, b = current
            pairs.append([a, b])
            partners[a].append(b)
            following, rung = next(exit_ for exit_ in routes[current]
                                   if exit_[0] != previous)
            rungs.append(rung)
            previous, current = current, following
        if current != start:
            raise RuntimeError("transport walk did not close at its start")
        cycles.append({"pairs": pairs, "rungs": rungs})

    winners = [[a, b] for a, others in enumerate(partners) for b in sorted(others)]
    return {"pairs": winners, "cycles": cycles, "candidate_pairs": len(routes),
            "transitions": sum(map(len, routes.values())) // 2}
