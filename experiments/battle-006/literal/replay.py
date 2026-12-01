"""Recheck a stratified graph sample by ordinary clause resolution."""

import argparse
import csv
import io
import itertools
import json
import os
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
popcount = getattr(int, "bit_count", lambda mask: bin(mask).count("1"))


def sample(graphs):
    strata = defaultdict(list)
    for index, graph in enumerate(graphs):
        if (graph["n"], graph["width"]) != (16, 5):
            continue
        edges = {tuple(edge) for edge in graph["edges"]}
        triangles = sum(
            (a, b) in edges and (a, c) in edges and (b, c) in edges
            for a, b, c in itertools.combinations(range(graph["n"]), 3)
        )
        strata[triangles].append(index)
    if sorted(strata) != list(range(6)) or min(map(len, strata.values())) < 3:
        raise ValueError("Unexpected triangle count strata for the order-16 census")
    return [group[j] for _, group in sorted(strata.items()) for j in (0, len(group) // 2, len(group) - 1)]


def axioms(graph, pair):
    by_vertex = [[] for _ in range(graph["n"])]
    for index, (a, b) in enumerate(graph["edges"]):
        by_vertex[a].append(index)
        by_vertex[b].append(index)
    variable_rows = [*by_vertex, [*pair, len(graph["edges"])]]
    return {
        (sum(1 << e for e, x in zip(indexes, values) if not x),
         sum(1 << e for e, x in zip(indexes, values) if x))
        for row, indexes in enumerate(variable_rows)
        for values in itertools.product((0, 1), repeat=3)
        if sum(values) % 2 != (row == 0)
    }


def verify_proof(graph, pair, trace):
    initial = axioms(graph, pair)
    rows = []
    width = 0
    for number, left, right, pivot, positive, negative in (
        tuple(map(int, line.split())) for line in trace.splitlines()
    ):
        if number != len(rows) or positive < 0 or negative < 0:
            raise ValueError(f"Bad clause at line {number}")
        width = max(width, popcount(positive) + popcount(negative))
        if left == right == pivot == -1:
            if (positive, negative) not in initial:
                raise ValueError(f"Invalid axiom at line {number}")
        else:
            if not 0 <= left < number or not 0 <= right < number or not 0 <= pivot <= len(graph["edges"]):
                raise ValueError(f"Invalid parents or pivot at line {number}")
            p1, n1 = rows[left]
            p2, n2 = rows[right]
            bit = 1 << pivot
            if not (p1 & bit and n2 & bit):
                raise ValueError(f"Wrong pivot polarity at line {number}")
            if (positive, negative) != ((p1 ^ bit) | p2, n1 | (n2 ^ bit)):
                raise ValueError(f"Bad resolvent at line {number}")
        rows.append((positive, negative))
    if not rows or rows[-1] != (0, 0) or width > 4:
        raise ValueError("Trace does not refute within width 4")
    return len(rows), width


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graphs", type=Path, help="Prior complete cubic graph census JSON")
    parser.add_argument("out", type=Path, help="Directory for independent labels and certificate")
    parser.add_argument("--jobs", type=int, default=min(os.cpu_count() or 1, 4))
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    graphs = json.loads(args.graphs.read_text())
    ids = sample(graphs)
    with tempfile.TemporaryDirectory(prefix="battle006-literal-") as scratch:
        binary = Path(scratch) / "literal-search"
        subprocess.run(
            [os.environ.get("CXX", "c++"), "-std=c++20", "-O3",
             HERE / "search.cpp", "-o", binary], check=True
        )

        def label(index):
            graph = graphs[index]
            lines = [f'{index} {graph["n"]} {len(graph["edges"])}',
                     *(f"{a} {b}" for a, b in graph["edges"])]
            proof = Path(scratch) / f"graph-{index}-refutation.txt"
            result = subprocess.run(
                [binary, proof],
                input="\n".join(lines) + "\n", text=True, capture_output=True, check=True
            )
            records = result.stdout.splitlines(keepends=True)
            if not records or records[0] != "graph_id,n,e1,e2,win\n":
                raise ValueError(f"Malformed output for graph {index}")
            (Path(scratch) / f"graph-{index}-labels.csv").write_text(result.stdout)
            print(f"Checked graph {index} ({len(records) - 1} pairs)", flush=True)
            return "".join(records[1:])

        with ThreadPoolExecutor(max_workers=args.jobs) as workers:
            output = "graph_id,n,e1,e2,win\n" + "".join(workers.map(label, ids))
        labels = list(csv.DictReader(io.StringIO(output)))
        expected = [
            (index, graphs[index]["n"], a, b)
            for index in ids
            for a, b in itertools.combinations(range(len(graphs[index]["edges"])), 2)
        ]
        actual = [tuple(map(int, (row["graph_id"], row["n"], row["e1"], row["e2"]))) for row in labels]
        if actual != expected or any(row["win"] not in {"0", "1"} for row in labels):
            raise ValueError("Missing or malformed sample results")
        args.out.mkdir(parents=True, exist_ok=True)
        (args.out / "literal-labels.csv").write_text(output)
        (args.out / "sample-ids.json").write_text(json.dumps(ids) + "\n")
        positives = [row for row in labels if row["win"] == "1"]
        if positives:
            index, a, b = (int(positives[0][key]) for key in ("graph_id", "e1", "e2"))
            proof = Path(scratch) / f"graph-{index}-refutation.txt"
            trace = proof.read_text()
            count, width = verify_proof(graphs[index], (a, b), trace)
            record = {
                "graph_id": index,
                "n": graphs[index]["n"],
                "edges": graphs[index]["edges"],
                "odd_charge_vertex": 0,
                "pairs": [[a, b]],
                "width": width,
                "proof_lines": count,
            }
            (args.out / "first-refutation.txt").write_text(trace)
            (args.out / "first-refutation.json").write_text(json.dumps(record, indent=2) + "\n")
            print(f"Verified ordinary proof: graph {index}, pair ({a},{b}), {count} lines, width {width}")
        print(f"Checked {len(labels)} pairs on {len(ids)} graphs, {len(positives)} width-four refutations")


if __name__ == "__main__":
    main()
