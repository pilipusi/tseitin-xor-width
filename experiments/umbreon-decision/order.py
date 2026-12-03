"""Try two incidence traversals and retain the order with the narrowest frontier."""

from collections import deque


def _width(order, variables, occurrences):
    remaining = {v: len(indices) for v, indices in occurrences.items()}
    live = peak = 0
    for index in order:
        for v in variables[index]:
            if remaining[v] == len(occurrences[v]):
                live += 1
            remaining[v] -= 1
            if remaining[v] == 0:
                live -= 1
        peak = max(peak, live)
    return peak


def _layout(variables, occurrences, depth_first):
    # Visit variable -> clause -> variable. Each clause has at most three
    # variables, so expanding all incident clauses once per variable is linear.
    rank = {}
    seen = set()
    for root in occurrences:
        if root in seen:
            continue
        seen.add(root)
        pending = deque([root])
        while pending:
            variable = pending.pop() if depth_first else pending.popleft()
            rank[variable] = len(rank)
            neighbors = []
            for index in occurrences[variable]:
                for other in variables[index]:
                    if other not in seen:
                        seen.add(other)
                        neighbors.append(other)
            pending.extend(reversed(neighbors) if depth_first else neighbors)

    # Emit a clause when its last variable is visited. Use buckets to keep
    # the input order among clauses completed at the same variable.
    buckets = [[] for _ in range(len(rank) + 1)]
    for index, clause_vars in enumerate(variables):
        bucket = max((rank[v] for v in clause_vars), default=-1) + 1
        buckets[bucket].append(index)
    return [index for bucket in buckets for index in bucket]


def choose_order(clauses):
    """Return (clauses in chosen order, strategy, input width, chosen width).

    The caller supplies validated clauses, each containing up to three signed
    literals. Width is the maximum number of variables shared by a prefix
    and its remaining suffix, measured across the entire formula. Input order
    wins ties. The choice is deterministic and uses clause structure alone.
    """
    clauses = list(clauses)
    variables = [tuple(dict.fromkeys(map(abs, c))) for c in clauses]
    occurrences = {}
    for index, clause_vars in enumerate(variables):
        for v in clause_vars:
            occurrences.setdefault(v, []).append(index)

    best_order = range(len(clauses))
    input_width = best_width = _width(best_order, variables, occurrences)
    strategy = "input"
    for name in ("incidence-dfs", "incidence-bfs"):
        order = _layout(variables, occurrences, depth_first=(name == "incidence-dfs"))
        width = _width(order, variables, occurrences)
        if width < best_width:
            strategy, best_order, best_width = name, order, width
    return [clauses[index] for index in best_order], strategy, input_width, best_width
