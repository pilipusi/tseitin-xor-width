"""Check a local obstruction to every one-pair win at orders ten and above."""

from itertools import combinations

from hunter import graph_stars


def _squares_at(stars, vertex):
    # Each square has a unique unordered pair of neighbors at the fixed
    # vertex and a unique vertex opposite it. Name it by its four edge IDs.
    squares = []
    for x, y in combinations(stars[vertex], 2):
        common = stars[x].keys() & stars[y].keys()
        for opposite in common - {vertex}:
            squares.append(sorted((stars[vertex][x], stars[vertex][y],
                                   stars[x][opposite], stars[y][opposite])))
    return sorted(squares)


def find_defect(edges):
    """Return a vertex whose complete list of squares has size other than two.

    No obstruction is returned below order ten, where the cube and K3,3 have
    winning pairs and different square counts. Edge IDs index the input order.
    """
    stars = graph_stars(list(edges))
    if len(stars) >= 10:
        for vertex in stars:
            squares = _squares_at(stars, vertex)
            if len(squares) != 2:
                return {"vertex": vertex, "squares": squares}
    return None


def verify_defect(edges, witness):
    """Raise ValueError unless the witness proves a graph-wide negative."""
    stars = graph_stars(list(edges))
    if len(stars) < 10:
        raise ValueError("the square obstruction requires at least ten vertices")
    if not isinstance(witness, dict) or set(witness) != {"vertex", "squares"}:
        raise ValueError("expected a vertex and a list of incident squares")
    vertex = witness["vertex"]
    squares = witness["squares"]
    try:
        exists = vertex in stars
    except TypeError:
        exists = False
    if not exists:
        raise ValueError("unknown witness vertex")
    if not isinstance(squares, list) or any(
        not isinstance(row, list) or len(row) != 4 or any(type(i) is not int for i in row)
        for row in squares
    ):
        raise ValueError("each square must be listed by four integer edge IDs")
    actual = _squares_at(stars, vertex)
    if actual != squares:
        raise ValueError("the list differs from the full set of incident squares")
    if len(actual) == 2:
        raise ValueError("this vertex lies in exactly two squares")
