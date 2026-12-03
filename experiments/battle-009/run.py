"""Find a one-pair width-four refutation, verify an outcome, or replay Battle 009."""

import argparse
import json
from pathlib import Path

from certificate import build, compile_resolution, verify, verify_resolution
from hunter import graph_stars, hunt
from negative import find_defect, verify_defect


HERE = Path(__file__).resolve().parent


def check_input(edges, charge):
    if (type(charge) is not int or any(len(e) != 2 or any(type(v) is not int for v in e)
                                       for e in edges)):
        raise ValueError("Use integer vertex labels and two endpoints per edge")
    vertices = {v for e in edges for v in e}
    if vertices != set(range(len(vertices))) or charge not in vertices:
        raise ValueError("Use vertex labels from 0 to n-1 and charge one of those vertices")


def capture(edges, charge=0):
    check_input(edges, charge)
    record = {"edges": [list(e) for e in edges], "odd_charge_vertex": charge}
    defect = find_defect(edges)
    if defect is not None:
        return {**record, "result": "no-winning-pair", "square_defect": defect}
    result = hunt(edges)
    if not result["cycles"]:
        return {**record, "result": "no-transport-cycle"}
    cycle = result["cycles"][0]
    pair = cycle["pairs"][0]
    proof = build(edges, cycle, charge)
    return {**record, "result": "width-four", "pair": pair, "parity_proof": proof,
            "ordinary_proof": compile_resolution(edges, pair, charge, proof)}


def check(record):
    edges = record["edges"]
    charge = record["odd_charge_vertex"]
    check_input(edges, charge)
    if record["result"] == "no-winning-pair":
        verify_defect(edges, record["square_defect"])
        defect = record["square_defect"]
        square_word = "square" if len(defect["squares"]) == 1 else "squares"
        return (f"No winning pair. Vertex {defect['vertex']} lies on "
                f"{len(defect['squares'])} {square_word}. Every ladder of this order requires two.")
    if record["result"] == "no-transport-cycle":
        if hunt(edges)["pairs"]:
            raise ValueError("A transport cycle exists")
        return "No winning pair. Recomputed every transport component."
    if record["result"] != "width-four":
        raise ValueError("Unknown result type")
    graph_stars(edges)
    pair = record["pair"]
    verify(edges, pair, charge, record["parity_proof"])
    trace = record["ordinary_proof"]
    width = verify_resolution(edges, pair, charge, trace)
    return (f"Winning pair {tuple(pair)}. Checked {len(trace):,} ordinary resolution "
            f"inferences ending in the empty clause, maximum width {width}.")


def demo(order):
    from challenge import make_cases
    for case in make_cases(order):
        if case.family in ("prism", "prism-rung-rung-switch"):
            print(f"{case.family} ({order} vertices) — {check(capture(case.edges))}")


def replay():
    from benchmark import run
    report = run()
    if report != json.loads((HERE / "results.json").read_text()):
        raise ValueError("Benchmark differs from the published results")
    for name in ("capture", "defect"):
        saved = json.loads((HERE / f"example-{name}.json").read_text())
        if saved != capture(saved["edges"], saved["odd_charge_vertex"]):
            raise ValueError(f"Rebuilt example {name} differs from the published certificate")
        print(check(saved))
    rows = report["cases"]
    print(f"{len(rows)} graph results reproduced; "
          f"{sum(row['cnf_pair_labels_checked'] for row in rows):,} exhaustive literal pair labels.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    demo_cmd = subs.add_parser("demo", help="Run an intact ladder and its two-edge switch")
    demo_cmd.add_argument("--order", type=int, default=20, help="Even number of vertices, at least 20")
    find_cmd = subs.add_parser("hunt", help='Read a JSON object with an "edges" array')
    find_cmd.add_argument("graph", type=Path)
    find_cmd.add_argument("--charge", type=int, default=0, help="Single charged vertex (default 0)")
    find_cmd.add_argument("--save", type=Path, help="Save the full checkable result")
    verify_cmd = subs.add_parser("check", help="Verify a saved result")
    verify_cmd.add_argument("certificate", type=Path)
    subs.add_parser("replay", help="Check the benchmark and both saved examples")
    args = parser.parse_args()
    if args.command == "replay":
        replay()
    elif args.command == "demo":
        demo(args.order)
    elif args.command == "hunt":
        record = capture(json.loads(args.graph.read_text())["edges"], args.charge)
        print(check(record))
        if args.save:
            args.save.write_text(json.dumps(record, separators=(",", ":")) + "\n")
    else:
        print(check(json.loads(args.certificate.read_text())))


if __name__ == "__main__":
    main()
