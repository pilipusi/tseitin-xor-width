"""Regenerate the order-18 corpus and cross-check the exact width scanners."""

import argparse
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
from tempfile import TemporaryDirectory

from run_scan import scan, summarize


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--switches', action='store_true', help='rerun the larger labeled one-switch scan')
    args = parser.parse_args()
    compiler = shlex.split(os.environ.get('CXX', 'c++'))
    with TemporaryDirectory(prefix='battle007-') as temp:
        build = Path(temp)
        order18 = build / 'trianglefree18.json'
        subprocess.run([sys.executable, HERE / 'corpus/generate.py', HERE / 'corpus/order16.json', order18], check=True)
        graphs = json.loads(order18.read_text())
        if graphs != json.loads((HERE / 'corpus/trianglefree18.json').read_text()):
            raise RuntimeError('the regenerated corpus differs from the checked corpus')

        filtered = build / 'scan'
        thorough = build / 'scan_coefficients'
        for source, target in [('scan.cpp', filtered), ('scan_coefficients.cpp', thorough)]:
            subprocess.run([*compiler, '-std=c++20', '-O3', HERE / source, '-o', target], check=True)
        direct = scan(graphs, filtered)
        independent = scan(graphs, thorough)
        saved = [tuple(map(int, row.split())) for row in (HERE / 'results/order18-all-pairs.txt').read_text().splitlines()]
        if len(direct) != len(graphs) or independent != saved:
            raise RuntimeError('the saved and regenerated scanner results differ')
        if any(a[:2] != b[:2] or a[3:] != b[3:] or b[2] != 351 for a, b in zip(direct, independent)):
            raise RuntimeError('the independent scanners disagree')
        result = summarize(graphs, direct)
        if result != json.loads((HERE / 'results/order18-results.json').read_text()):
            raise RuntimeError('the order-18 summary differs')
        print(f'Agreed on all {sum(row[2] for row in independent):,} pair choices.', flush=True)
        print(json.dumps(result['by_order'], indent=2), flush=True)

        if args.switches:
            switched = build / 'switches.json'
            subprocess.run([sys.executable, HERE / 'switches.py', switched], check=True)
            graphs = json.loads(switched.read_text())
            result = summarize(graphs, scan(graphs, filtered))
            if result['by_order'] != json.loads((HERE / 'results/switch-summary.json').read_text()):
                raise RuntimeError('the one-switch summary differs')
            print(json.dumps(result['by_order'], indent=2), flush=True)


if __name__ == '__main__':
    main()
