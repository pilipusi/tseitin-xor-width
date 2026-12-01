"""Compile and replay the one-pair width-four census on baseline-width-five graphs."""

import argparse
import json
import os
from pathlib import Path
import shlex
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent


def input_lines(graphs):
    for graph_id, graph in enumerate(graphs):
        if graph["width"] != 5:
            continue
        edges = graph["edges"]
        header = [graph_id, graph["n"], len(edges)]
        yield " ".join(str(value) for value in header)
        yield from (f"{u} {v}" for u, v in edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graphs", type=Path, default=HERE / "cubic_4_to_16_widths.json")
    parser.add_argument("--output", type=Path, default=HERE / "outcomes.csv")
    parser.add_argument("--cxx", default=os.environ.get("CXX", "c++"))
    args = parser.parse_args()

    graphs = json.loads(args.graphs.read_text())
    with tempfile.TemporaryDirectory() as work:
        executable = Path(work) / "label_trials"
        command = shlex.split(args.cxx) + [
            "-O3", "-std=c++20", str(HERE / "label_trials.cpp"), "-o", str(executable)
        ]
        subprocess.run(command, check=True)
        encoded = "\n".join(input_lines(graphs)) + "\n"
        trial_file = tempfile.NamedTemporaryFile(
            "w", dir=args.output.parent, prefix=f".{args.output.name}.", delete=False
        )
        temporary_output = Path(trial_file.name)
        try:
            with trial_file:
                subprocess.run([str(executable)], text=True, input=encoded, stdout=trial_file,
                               check=True)
            temporary_output.replace(args.output)
        finally:
            temporary_output.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
