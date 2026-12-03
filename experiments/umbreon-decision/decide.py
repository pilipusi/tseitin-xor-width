"""Decide signed CNF of clause width at most three by a frontier sweep."""

import argparse
import json
import sys
from pathlib import Path

from order import choose_order


def decide(clauses, *, auto_order=False):
    """Return a SAT decision and work counts for the supplied clause order.

    Variable names are arbitrary positive integers; negative literals negate
    them. The frontier after a clause consists of variables used on both sides
    of that cut. A row assigns those variables and extends to a satisfying
    assignment of the processed prefix. Counts include the initial empty row.
    The sweep stops as soon as the set of reachable rows becomes empty.
    """
    if isinstance(clauses, (str, bytes, dict)):
        raise ValueError("expected an iterable of clauses")
    try:
        clauses = list(clauses)
    except TypeError as error:
        raise ValueError("expected an iterable of clauses") from error

    for index, clause in enumerate(clauses):
        if not isinstance(clause, (list, tuple)) or len(clause) > 3:
            raise ValueError(f"expected a clause of 0 to 3 literals at position {index}")
        for literal in clause:
            if type(literal) is not int or literal == 0:
                raise ValueError(f"expected a signed nonzero integer in clause {index}")

    layout = {}
    if auto_order:
        clauses, strategy, original_width, chosen_width = choose_order(clauses)
        layout = {"layout": strategy, "input_width": original_width, "chosen_width": chosen_width}
    last = {abs(literal): index for index, clause in enumerate(clauses) for literal in clause}

    frontier = []
    states = {0}
    peak_frontier = 0
    peak_states = 1
    rows_examined = 0
    processed = 0
    for index, clause in enumerate(clauses):
        old_width = len(frontier)
        variables = frontier.copy()
        positions = {variable: bit for bit, variable in enumerate(variables)}
        positive = negative = 0
        for literal in clause:
            variable = abs(literal)
            if variable not in positions:
                positions[variable] = len(variables)
                variables.append(variable)
            bit = 1 << positions[variable]
            if literal > 0:
                positive |= bit
            else:
                negative |= bit

        # Newly encountered variables occupy the high bits. There are at most
        # three. Delete the expired bit positions from high to low, so that
        # each lower position still has its original index at deletion time.
        choices = [value << old_width for value in range(1 << (len(variables) - old_width))]
        erase_masks = [(1 << bit) - 1 for bit in reversed(range(len(variables)))
                       if last[variables[bit]] == index]
        frontier = [variable for variable in variables if last[variable] > index]
        next_states = set()
        rows_examined += len(states) * len(choices)
        for state in states:
            for choice in choices:
                row = state | choice
                if not ((row & positive) or (~row & negative)):
                    continue
                for low in erase_masks:
                    row = (row & low) | ((row >> 1) & ~low)
                next_states.add(row)
        states = next_states
        processed = index + 1
        peak_frontier = max(peak_frontier, len(frontier))
        peak_states = max(peak_states, len(states))
        if not states:
            break

    return {"satisfiable": bool(states), "peak_frontier": peak_frontier,
            "peak_states": peak_states, "clauses_processed": processed,
            "rows_examined": rows_examined, **layout}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formula", nargs="?", type=Path,
                        help='JSON object with a "clauses" array; defaults to stdin')
    parser.add_argument("--given-order", action="store_true", help="Use the supplied clause order")
    args = parser.parse_args()
    try:
        data = json.loads(args.formula.read_text()) if args.formula else json.load(sys.stdin)
        if not isinstance(data, dict) or "clauses" not in data:
            raise ValueError('expected a JSON object with a "clauses" array')
        print(json.dumps(decide(data["clauses"], auto_order=not args.given_order)))
    except (ValueError, OSError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")


if __name__ == "__main__":
    main()
