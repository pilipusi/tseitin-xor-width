"""Replay the labeled panel and cross-check the small cases by ordinary CNF resolution."""

import csv
from io import StringIO
from itertools import combinations
from math import comb
import os
from pathlib import Path
import subprocess
import tempfile

from certificate import build, verify, compile_resolution, verify_resolution
from challenge import make_cases, random_control, small_cases
from hunter import hunt
from local_rule import square_screen
from negative import find_defect, verify_defect


HERE = Path(__file__).resolve().parent
ORDERS = (20, 42, 64, 128, 256, 512, 1024, 2048, 4096)
SEED = 9009


def literal_oracle(cases):
    """Run the repository's signed-clause solver, and require one label per pair."""
    source = HERE.parent / "battle-006" / "literal" / "search.cpp"
    stream = []
    for i, case in enumerate(cases):
        n = 2 * len(case.edges) // 3
        stream.append(f"{i} {n} {len(case.edges)}")
        stream.extend(f"{u} {v}" for u, v in case.edges)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "literal"
        subprocess.run([os.environ.get("CXX", "c++"), "-O3", "-std=c++20", source, "-o", exe],
                       check=True)
        result = subprocess.run([exe], input="\n".join(stream) + "\n", text=True,
                                stdout=subprocess.PIPE, check=True)
    rows = iter(csv.DictReader(StringIO(result.stdout)))
    winners = {}
    for i, case in enumerate(cases):
        found = set()
        n = 2 * len(case.edges) // 3
        for a, b in combinations(range(len(case.edges)), 2):
            row = next(rows, None)
            if (row is None or tuple(int(row[k]) for k in ("graph_id", "n", "e1", "e2"))
                    != (i, n, a, b) or row["win"] not in ("0", "1")):
                raise ValueError(f"Missing or invalid literal label for {case.case_id} {(a,b)}")
            if row["win"] == "1":
                found.add((a, b))
        winners[case.case_id] = found
    if next(rows, None) is not None:
        raise ValueError("Extra labels in the ordinary resolution oracle")
    return winners


def run():
    cases = small_cases(SEED)
    for order in ORDERS:
        cases.extend(make_cases(order, SEED))
    cases.extend(random_control(20, SEED + i) for i in range(6))
    if len({case.case_id for case in cases}) != len(cases):
        raise ValueError("Duplicate labeled graph in benchmark")
    small = [case for case in cases if len(case.edges) <= 30]
    oracle = literal_oracle(small)
    rows = []
    for case in cases:
        outcome = hunt(case.edges)
        local, uniform = square_screen(case.edges)
        actual = set(map(tuple, outcome["pairs"]))
        if actual != case.expected_pairs or (case.case_id in oracle and actual != oracle[case.case_id]):
            raise ValueError(f"Pair-set mismatch on {case.case_id}")
        n = 2 * len(case.edges) // 3
        defect = find_defect(case.edges)
        if defect is not None:
            verify_defect(case.edges, defect)
            if actual:
                raise ValueError("A square defect rejected a winning graph")
        covered = set()
        parity_steps = 0
        literal_lines = 0
        for cycle in outcome["cycles"]:
            pair = cycle["pairs"][0]
            proof = build(case.edges, cycle, charge_vertex=0)
            verify(case.edges, pair, 0, proof)
            covered.update(map(tuple, cycle["pairs"]))
            trace = compile_resolution(case.edges, pair, 0, proof)
            if verify_resolution(case.edges, pair, 0, trace) != 4:
                raise ValueError("Expected an ordinary width-four refutation")
            literal_lines += len(trace)
            parity_steps += len(proof["steps"])
        if covered != actual:
            raise ValueError("Cycle witnesses do not cover the returned pairs")
        rows.append({
            "id": case.case_id, "family": case.family, "vertices": n,
            "possible_pairs": comb(len(case.edges), 2),
            "transport_candidates": outcome["candidate_pairs"], "transport_transitions": outcome["transitions"],
            "winning_pairs": len(actual), "checked_cycle_proofs": len(outcome["cycles"]),
            "checked_square_defect": defect is not None, "parity_steps": parity_steps,
            "cnf_pair_labels_checked": comb(len(case.edges), 2) if case.case_id in oracle else 0,
            "ordinary_derived_lines": literal_lines,
            "square_candidates": len(local), "square_hits": len(local & actual),
            "all_vertices_on_two_squares": uniform,
            "vertices_on_two_squares": case.square_histogram.get(2, 0)
        })
    return {"seed": SEED, "structured_orders": list(ORDERS), "hamiltonian_control_seeds":
            list(range(SEED, SEED + 6)), "cases": rows}
