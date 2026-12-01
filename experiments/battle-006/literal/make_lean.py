"""Generate a Lean proof module from the independent ordinary resolution trace."""

import argparse
import json
from pathlib import Path

from replay import verify_proof


def lean_pairs(pairs):
    return "[" + ", ".join(f"({a}, {b})" for a, b in pairs) + "]"


def generate(record, trace):
    pair, = record["pairs"]
    count, actual_width = verify_proof(record, pair, trace)
    if record["odd_charge_vertex"] != 0 or actual_width != 4 or count != record["proof_lines"]:
        raise ValueError("Trace and witness metadata differ")
    text = f"""import Resolution

set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace Battle006
open Hunt6

def graphId : Nat := {record["graph_id"]}
def edges : List Edge := {lean_pairs(record["edges"])}
def pairs : List Edge := {lean_pairs(record["pairs"])}
def vars : Nat := edges.length + pairs.length
def formula : List Clause :=
  tseitinWithXors {record["n"]} edges pairs (fun v => v == 0)
"""
    lines = [text]
    for number, left, right, pivot, positive, negative in (
        tuple(map(int, row.split())) for row in trace.splitlines()
    ):
        lines.append(
            f"private theorem step{number} : Derives vars formula 4 ⟨{positive}, {negative}⟩ :="
        )
        if left == right == pivot == -1:
            lines.append("  Derives.initial (by decide) (by decide) (by decide) (by decide)")
        else:
            lines.append(
                f"  Derives.checkedStep (pivot := ⟨{pivot}, by decide⟩) step{left} step{right}\n"
                "    (by decide) (by decide) (by decide) (by decide)"
            )
        lines.append("")
    lines.append(
        f"theorem heldOutWidthFour : Derives vars formula 4 emptyClause := step{count - 1}\n\n"
        "#print axioms heldOutWidthFour\n\n"
        "end Battle006\n"
    )
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness", type=Path)
    parser.add_argument("trace", type=Path)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.write_text(generate(json.loads(args.witness.read_text()), args.trace.read_text()))


if __name__ == "__main__":
    main()
