"""Enumerate the complete order-18 triangle-free cubic corpus from order 16."""

import argparse
import json
import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('order16', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    graphs = [graph for graph in json.loads(args.order16.read_text()) if graph['n'] == 16]
    if len(graphs) != 4060:
        raise ValueError('The order-16 corpus must contain all 4,060 representatives')
    source = Path(__file__).with_name('generate.cpp').resolve()
    edges = [f'{min(a,b)} {max(a,b)}' for graph in graphs for a, b in graph['edges']]
    with TemporaryDirectory(prefix='battle007-corpus-') as scratch:
        solver = Path(scratch) / 'generate'
        subprocess.run(shlex.split(os.environ.get('CXX', 'c++')) +
                       ['-std=c++20', '-O3', str(source), '-o', str(solver)], check=True)
        result = subprocess.run([str(solver)], input=f'{len(graphs)}\n' + '\n'.join(edges) + '\n',
                                text=True, capture_output=True, check=True)
    out = json.loads(result.stdout)
    if len(out) != 7805:
        raise ValueError('Order-18 count disagrees with the independently published count 7,805')
    args.output.write_text(result.stdout)
    print(result.stderr, end='')


if __name__ == '__main__':
    main()
