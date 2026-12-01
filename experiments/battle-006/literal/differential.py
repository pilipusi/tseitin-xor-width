"""Compare the ordinary-resolution sample with the parity-saturation census."""

import argparse
import csv
import gzip
import json
from pathlib import Path


def rows(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as handle:
        for row in csv.DictReader(handle):
            key = tuple(int(row[field]) for field in ("graph_id", "n", "e1", "e2"))
            yield key, int(row["win"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("census", type=Path)
    parser.add_argument("sample", type=Path)
    args = parser.parse_args()
    literal = {}
    for key, win in rows(args.sample):
        if key in literal or win not in (0, 1):
            raise ValueError(f"Invalid or repeated sample row {key}")
        literal[key] = win
    graph_ids = {key[0] for key in literal}
    parity = {}
    for key, win in rows(args.census):
        if key[0] not in graph_ids:
            continue
        if key in parity or win not in (0, 1):
            raise ValueError(f"Invalid or repeated census row {key}")
        parity[key] = win
    if parity.keys() != literal.keys():
        raise ValueError("Census and independent sample cover different trials")
    disagreements = [key for key in literal if literal[key] != parity[key]]
    if disagreements:
        raise ValueError(f"{len(disagreements)} divergent trials, first {disagreements[0]}")
    print(json.dumps({
        "orders": sorted({key[1] for key in literal}),
        "graphs": len(graph_ids),
        "trials": len(literal),
        "refutations": sum(literal.values()),
        "disagreements": 0,
    }, indent=2))


if __name__ == "__main__":
    main()
