"""Recreate the decision benchmarks and check the results against independent oracles."""

import argparse
import json
import random
from itertools import product
from pathlib import Path

from circuits import case
from decide import decide


HERE = Path(__file__).resolve().parent


def differential():
    rng = random.Random(613)
    counts = [0, 0]
    for i in range(1200):
        n = 1 + i % 9
        clauses = [tuple(rng.choice((-1, 1)) * rng.randint(1, n)
                         for _ in range(rng.randint(1, 3)))
                   for _ in range(rng.randrange(20))]
        if i % 37 == 0:
            clauses.insert(len(clauses) // 2, ())
        answer = any(all(any(a[abs(v) - 1] == (v > 0) for v in clause) for clause in clauses)
                     for a in product((False, True), repeat=n))
        counts[int(answer)] += 1
        for order in (clauses, list(reversed(clauses))):
            for automatic in (False, True):
                if decide(order, auto_order=automatic)["satisfiable"] != answer:
                    raise ValueError(f"Truth-table mismatch in case {i}")
    return {"formulas": sum(counts), "orders_per_formula": 2, "modes_per_order": 2, "sat": counts[1], "unsat": counts[0]}


def connected_ring(bits, twisted):
    def link(x, y, flip=False):
        if flip:
            return [(x, y), (-x, -y)]
        return [(-x, y), (x, -y)]

    copies = [link(i, bits + i) for i in range(1, bits + 1)]
    cycle = [link(i, i + 1) for i in range(1, bits)] + [link(bits, 1, twisted)]
    prefix_first = [clause for group in copies + cycle for clause in group]
    interleaved = [clause for pair in zip(copies, cycle) for group in pair for clause in group]
    if sorted(prefix_first) != sorted(interleaved):
        raise ValueError("The two clause orders differ in content")
    return prefix_first, interleaved


def ring_benchmark():
    rows = []
    for bits in (4, 8, 12, 16):
        for twist in (False, True):
            prefix, interleaved = connected_ring(bits, twist)
            first, second = decide(prefix), decide(interleaved)
            automatic = decide(prefix, auto_order=True)
            if automatic["satisfiable"] != first["satisfiable"]:
                raise ValueError("Automatic layout changed the decision")
            if first["satisfiable"] != (not twist) or second["satisfiable"] != (not twist):
                raise ValueError("Cycle parity and SAT decision disagree")
            if first["peak_states"] < 2**bits:
                raise ValueError("Expected every prefix assignment at the middle cut")
            rows.append({"bits": bits, "twist": twist, "clauses": len(prefix),
                         "prefix_first": first, "interleaved": second, "automatic": automatic})
    return rows


def circuit_benchmark():
    rows = []
    for wires, gates, seed, offsets in CIRCUITS:
        for offset in offsets:
            clauses, fixed = case(wires, gates, seed, offset=offset)
            result = decide(clauses, auto_order=True)
            if result["satisfiable"] != (fixed > 0):
                raise ValueError("CNF and gate simulation disagree")
            rows.append({"wires": wires, "gates": gates, "seed": seed, "offset": offset,
                         "returning_inputs": fixed, "clauses": len(clauses),
                         "variables": len({abs(v) for c in clauses for v in c}), **result})
    return rows


CIRCUITS = (
    (3, 24, 103, range(8)),
    (4, 64, 104, range(16)),
    (3, 257, 105, (0, 1, 3, 7)),
    (4, 1024, 106, (0, 1, 5, 11)),
    (4, 4096, 9009, (0, 1)),
)


def run():
    return {"truth_tables": differential(), "circuits": circuit_benchmark(), "rings": ring_benchmark()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-results", action="store_true")
    args = parser.parse_args()
    results = run()
    path = HERE / "results.json"
    if args.write_results:
        path.write_text(json.dumps(results, indent=2) + "\n")
    elif results != json.loads(path.read_text()):
        raise SystemExit("Replay differs from saved results")
    t = results["truth_tables"]
    print(f"Truth tables agreed on {t['formulas']} formulas in both orders.")
    for name in ("circuits", "rings"):
        print(f"{len(results[name])} {name} checked.")
