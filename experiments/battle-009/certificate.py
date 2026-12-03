"""Construct and check width-four ladder proofs in parity and ordinary resolution.

Variables and proof line IDs start at zero. In literal sets, +(i+1) and -(i+1)
stand for variable i and its negation. Only references and pivots are serialized;
the verifiers reconstruct every line from the graph and the designated pair.
"""

from itertools import product


def _index(i, length):
    return type(i) is int and 0 <= i < length


def _seeds(edges, pair, charge_vertex):
    size = 2 * len(edges) // 3
    if not _index(charge_vertex, size):
        raise ValueError("invalid charged vertex")
    if len(pair) != 2 or pair[0] == pair[1] or not all(
        _index(i, len(edges)) for i in pair
    ):
        raise ValueError("expected two distinct input edge IDs")
    stars = [[] for _ in range(size)]
    seen = set()
    for i, (a, b) in enumerate(edges):
        if not _index(a, size) or not _index(b, size) or a == b:
            raise ValueError("invalid edge")
        key = tuple(sorted((a, b)))
        if key in seen:
            raise ValueError("duplicate edge")
        seen.add(key)
        stars[a].append(i)
        stars[b].append(i)
    if any(len(star) != 3 for star in stars):
        raise ValueError("expected a cubic graph on consecutive vertex IDs")
    rows = [(frozenset(star), int(v == charge_vertex)) for v, star in enumerate(stars)]
    rows.append((frozenset((*pair, len(edges))), 0))
    return rows


def build(edges, cycle, charge_vertex=0):
    """Build a parity proof for cycle['pairs'][0] using its ordered rung edges."""
    pair = cycle["pairs"][0]
    rows = _seeds(edges, pair, charge_vertex)
    definition = len(rows) - 1
    steps = []
    prefix = definition
    for rung in cycle["rungs"]:
        if not _index(rung, len(edges)):
            raise ValueError("invalid rung edge ID")
        a, b = edges[rung]
        column = len(rows) + len(steps)
        steps.append([a, b])
        steps.append([prefix, column])
        prefix = column + 1
    steps.append([prefix, definition])
    proof = {"steps": steps}
    verify(edges, pair, charge_vertex, proof)
    return proof


def _replay(edges, pair, charge_vertex, proof):
    rows = _seeds(edges, pair, charge_vertex)
    for a, b in proof["steps"]:
        if not _index(a, len(rows)) or not _index(b, len(rows)):
            raise ValueError("parity parent is not an earlier line")
        left, p = rows[a]
        right, q = rows[b]
        if not left & right or len(left | right) > 5:
            raise ValueError("disallowed width-four parity addition")
        rows.append((left ^ right, p ^ q))
    if rows[-1] != (frozenset(), 1):
        raise ValueError("last equation must be 0 = 1")
    return rows


def verify(edges, pair, charge_vertex, proof):
    """Check a parity refutation directly, without using any strip information."""
    _replay(edges, pair, charge_vertex, proof)


def _cnf(row):
    """Parity CNF, ordered lexicographically by assignments to sorted variable IDs."""
    support, rhs = row
    variables = sorted(support)
    for bits in product((0, 1), repeat=len(variables)):
        if sum(bits) % 2 != rhs:
            yield frozenset(-(v + 1) if bit else v + 1 for v, bit in zip(variables, bits))


def compile_resolution(edges, pair, charge_vertex, proof):
    """Expand every parity addition into explicit ordinary resolution steps.

    To derive one output clause, fix its falsifying assignment on the private
    variables. Branch over every shared variable. Each leaf assignment falsifies
    precisely one of the two parent parities. Resolve sibling clauses while
    returning from the leaves. The first pivot joins the private supports,
    and every later pivot deletes another shared variable.
    """
    rows = _replay(edges, pair, charge_vertex, proof)
    nseed = len(rows) - len(proof["steps"])
    lines = []
    ids = {}
    offset = 0
    for row in rows[:nseed]:
        for clause in _cnf(row):
            ids.setdefault(clause, offset)
            offset += 1

    for i, (a, b) in enumerate(proof["steps"], nseed):
        left = rows[a][0]
        right = rows[b][0]
        shared = sorted(left & right)

        def derive(conflict, depth):
            if depth == len(shared):
                left_clause = frozenset(t for t in conflict if abs(t) - 1 in left)
                if sum(t < 0 for t in left_clause) % 2 != rows[a][1]:
                    return left_clause
                return frozenset(t for t in conflict if abs(t) - 1 in right)
            pivot = shared[depth]
            literal = pivot + 1
            pos = derive(conflict | {literal}, depth + 1)
            neg = derive(conflict | {-literal}, depth + 1)
            result = (pos - {literal}) | (neg - {-literal})
            if result not in ids:
                ids[result] = offset + len(lines)
                lines.append([ids[pos], ids[neg], pivot])
            return result

        for clause in _cnf(rows[i]):
            if clause not in ids:
                result = derive(clause, 0)
                if result != clause:
                    raise ValueError("resolution expansion failed to derive the target")

    return lines


def verify_resolution(edges, pair, charge_vertex, lines):
    """Replay literal clauses only. Return the maximum clause width observed."""
    clauses = [c for row in _seeds(edges, pair, charge_vertex) for c in _cnf(row)]
    max_width = max(map(len, clauses))
    for a, b, pivot in lines:
        if not _index(a, len(clauses)) or not _index(b, len(clauses)):
            raise ValueError("resolution parent is not an earlier line")
        if not _index(pivot, len(edges) + 1):
            raise ValueError("unknown pivot variable")
        literal = pivot + 1
        left = clauses[a]
        right = clauses[b]
        if literal not in left or -literal not in right:
            raise ValueError("missing complementary pivot literals")
        clause = (left - {literal}) | (right - {-literal})
        if len(clause) > 4 or any(-t in clause for t in clause):
            raise ValueError("width exceeds four or clause is tautological")
        max_width = max(max_width, len(clause))
        clauses.append(clause)
    if clauses[-1]:
        raise ValueError("last clause must be empty")
    return max_width
