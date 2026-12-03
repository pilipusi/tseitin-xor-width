"""Seeded reversible-circuit tests for a CNF decision engine.

A satisfying assignment is an execution whose output equals its input XOR
the chosen offset. No input wire is pinned. Variable IDs start at one.
"""

from hashlib import sha256
from itertools import combinations


def _gates(wires, length, seed):
    options = [
        [(target, controls)
         for target in range(wires)
         for controls in combinations([i for i in range(wires) if i != target], arity)]
        for arity in range(3)
    ]
    for i in range(length):
        data = sha256(f"umbreon-circuit/v1/{wires}/{seed}/{i}".encode()).digest()
        group = options[data[0] % 3]
        yield group[int.from_bytes(data[1:5], "big") % len(group)]


def _encode(wires, gates, offset):
    current = list(range(1, wires + 1))
    last_var = wires
    clauses = []
    for target, controls in gates:
        old_target = current[target]
        if not controls:
            last_var += 1
            new_target = last_var
            clauses.extend(((old_target, new_target), (-old_target, -new_target)))
        else:
            control = current[controls[0]]
            if len(controls) == 2:
                a, b = control, current[controls[1]]
                last_var += 1
                control = last_var
                clauses.extend(((-a, -b, control), (a, -control), (b, -control)))
            last_var += 1
            new_target = last_var
            clauses.extend(((old_target, control, -new_target),
                            (old_target, -control, new_target),
                            (-old_target, control, new_target),
                            (-old_target, -control, -new_target)))
        current[target] = new_target

    for wire, final_var in enumerate(current):
        initial_lit = (wire + 1) * (-1 if (offset >> wire) & 1 else 1)
        clauses.extend(((-final_var, initial_lit), (final_var, -initial_lit)))
    return clauses


def _fixed_inputs(wires, gates, offset):
    # This oracle manipulates whole wire words. It does not read the CNF.
    states = list(range(1 << wires))
    for target, controls in gates:
        mask = sum(1 << c for c in controls)
        states = [value ^ (1 << target) if value & mask == mask else value for value in states]
    return {initial for initial, final in enumerate(states) if initial ^ final == offset}


def case(wires, gates, seed, *, offset=0):
    """Return (signed CNF clauses, number of compatible initial wire words).

    The three gate types are NOT, controlled NOT, and doubly controlled NOT
    (Toffoli). A seed specifies a gate stream. Offset changes only the closing
    signs. The encoding assigns one fresh variable per target update and one
    extra AND variable per Toffoli; all other wires keep their variable IDs.
    """
    if type(wires) is not int or wires not in (3, 4):
        raise ValueError("wires must be 3 or 4")
    if type(gates) is not int or gates < 0 or type(seed) is not int:
        raise ValueError("use a nonnegative gate count and an integer seed")
    if type(offset) is not int or not 0 <= offset < 1 << wires:
        raise ValueError("offset must fit in the initial wire word")
    program = list(_gates(wires, gates, seed))
    return _encode(wires, program, offset), len(_fixed_inputs(wires, program, offset))


def self_test():
    # Enumerate every CNF assignment for short programs, including private
    # variables. Every accepted initial word should have one extension.
    checks = 0
    for wires in (3, 4):
        examples = [[], [(0, ())], [(1, (0,))], [(2, (0, 1))],
                    [(2, (0, 1)), (2, (0, 1))],
                    [(2, (0, 1)), (0, (2,))], list(_gates(wires, 3, 93))]
        for program in examples:
            for offset in range(1 << wires):
                expected = _fixed_inputs(wires, program, offset)
                clauses = _encode(wires, program, offset)
                variables = max(abs(lit) for row in clauses for lit in row)
                solutions = []
                for assignment in range(1 << variables):
                    if all(any(bool(assignment & (1 << (abs(lit) - 1))) == (lit > 0)
                               for lit in row) for row in clauses):
                        solutions.append(assignment % (1 << wires))
                if len(solutions) != len(expected) or set(solutions) != expected:
                    raise AssertionError((wires, program, offset, solutions, expected))
                checks += 1
    print(f"Verified CNF and gate semantics on {checks} short programs with offsets.")


if __name__ == "__main__":
    self_test()
