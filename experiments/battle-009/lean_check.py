"""Kernel-check the saved capture using the repository's ordinary-resolution rules."""

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from certificate import _cnf, _seeds, verify_resolution


HERE = Path(__file__).resolve().parent
LEAN_SOURCE = HERE.parents[1] / "lean"


def source(capture):
    edges, pair = capture["edges"], capture["pair"]
    charge, steps = capture["odd_charge_vertex"], capture["ordinary_proof"]
    verify_resolution(edges, pair, charge, steps)
    rows = _seeds(edges, pair, charge)
    n = len(rows) - 1
    edge_list = ", ".join(f"({a}, {b})" for a, b in edges)
    parts = [f"""import Resolution
set_option maxRecDepth 8192
set_option maxHeartbeats 0

namespace Battle009
open Hunt6
def edges : List Edge := [{edge_list}]
def variables : Nat := edges.length + 1
def formula : List Clause :=
  tseitinWithXors {n} edges [({pair[0]}, {pair[1]})] (fun v => v == {charge})
"""]
    masks = []

    def append(pos, neg, term):
        parts.append(f"private theorem line{len(masks)} : "
                     f"Derives variables formula 4 ⟨{pos}, {neg}⟩ :=\n  {term}")
        masks.append((pos, neg))

    for row in rows:
        for clause in _cnf(row):
            pos = sum(1 << (x - 1) for x in clause if x > 0)
            neg = sum(1 << (-x - 1) for x in clause if x < 0)
            append(pos, neg, "Derives.initial (by decide) (by decide) (by decide) (by decide)")

    for a, b, pivot in steps:
        bit = 1 << pivot
        p, q = masks[a]
        r, s = masks[b]
        append((p & ~bit) | r, q | (s & ~bit),
               f"Derives.checkedStep (pivot := ⟨{pivot}, by decide⟩) line{a} line{b}"
               " (by decide) (by decide) (by decide) (by decide)")

    parts.append(f"""theorem captureWidthFour : Derives variables formula 4 emptyClause :=
  line{len(masks) - 1}
#print axioms captureWidthFour
end Battle009
""")
    return "\n\n".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean", help="Lean 4.19.0 executable")
    args = parser.parse_args()
    lean = str(Path(args.lean).resolve()) if os.sep in args.lean else args.lean
    capture = json.loads((HERE / "example-capture.json").read_text())
    with tempfile.TemporaryDirectory(prefix="umbreon-lean-") as scratch:
        build = Path(scratch)
        env = {**os.environ, "LEAN_PATH": str(build)}
        for name in ("lean-toolchain", "Resolution.lean"):
            shutil.copyfile(LEAN_SOURCE / name, build / name)
        (build / "Capture.lean").write_text(source(capture))
        for arguments in (["--version"], ["-o", "Resolution.olean", "Resolution.lean"],
                          ["-DwarningAsError=true", "Capture.lean"]):
            subprocess.run([lean, *arguments], cwd=build, env=env, check=True)


if __name__ == "__main__":
    main()
