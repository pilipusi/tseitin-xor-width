"""Check the width certificates and rerun the matching censuses."""

import argparse
import json
from math import comb
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
from tempfile import TemporaryDirectory

from verify_orbit_counts import edge_actions


ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def checked_input(name, file):
    graph = (ROOT / file).read_text()
    n, m, *entries = map(int, graph.split())
    edges = list(zip(entries[:2 * m:2], entries[1:2 * m:2]))
    group_size, *table = entries[2 * m:]
    certificate = json.loads((ROOT / 'certificates' / f'{name}.json').read_text())
    require(certificate['n'] == n and certificate['edges'] == [list(edge) for edge in edges],
            f'graph input and certificate disagree for {name}')
    supplied = {tuple(table[i:i + m]) for i in range(0, len(table), m)}
    require(len(table) == group_size * m and len(supplied) == group_size
            and supplied == edge_actions(n, edges), f'incorrect automorphism table for {name}')
    return graph


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--jobs', type=int, default=min(6, os.cpu_count() or 1))
    options = parser.parse_args()
    if options.jobs < 1:
        parser.error('--jobs must be positive')

    subprocess.run([sys.executable, str(ROOT / 'verify.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'verify_orbit_counts.py')], check=True)
    graph = checked_input('Dodecahedral', 'graph.txt')
    compiler = shlex.split(os.environ.get('CXX', 'c++'))
    with TemporaryDirectory(prefix='hunt6-replay-') as directory:
        binaries = {}
        for program in ('search', 'incremental', 'filtered'):
            binary = str(Path(directory) / program)
            subprocess.run([*compiler, '-O3', '-std=c++17', '-pthread',
                            str(ROOT / f'{program}.cpp'), '-o', binary], check=True)
            binaries[program] = binary

        def run(program, *arguments, input_graph=graph):
            result = subprocess.run([binaries[program], *map(str, arguments)], input=input_graph,
                                    text=True, stdout=subprocess.PIPE, check=True)
            print(result.stdout, end='', flush=True)
            return result.stdout

        print('Width 5 through budget 2', flush=True)
        result = run('search', 'all', 2, 5)
        require(re.findall(r'k=(\d+), orbits tested=(\d+), refuting=(\d+)', result)
                == [('1', '8', '0'), ('2', '763', '0')] and 'exhausted=1' in result,
                'unexpected budget-two census result')

        print('Width 4 at budget 5', flush=True)
        result = run('incremental', 5, options.jobs, 0)
        require([tuple(map(int, line.split())) for line in result.splitlines()]
                == [(2, 763, 0), (3, 75_055, 0), (4, 5_128_864, 0), (5, 236_657_122, 0)],
                'unexpected budget-five census result')

        print('Width 4 at budget 6', flush=True)
        result = run('filtered', options.jobs)
        require(re.findall(r'trigger_size (\d+) representatives (\d+)', result)
                == [('3', '25'), ('4', '220'), ('5', '547')], 'unexpected matching template counts')
        completions = 25 * comb(24, 6) * 15 + 220 * comb(22, 4) * 3 + 547 * comb(20, 2)
        require(f'completion_tests {completions}\n' in result and 'refuting_closures 0\n' in result,
                'unexpected budget-six census result')

        checks = [('Desargues', 10, 136_540_830), ('Pappus', 9, 97_000_657)]
        for name, threshold, completions in checks:
            input_graph = checked_input(name, f'{name}.txt')
            print(f'{name}, width 4 at budget 8', flush=True)
            result = run('filtered', options.jobs, threshold, 8, 'nonincident', input_graph=input_graph)
            require('refuting_closures 0\n' in result and f'completion_tests {completions}\n' in result,
                    f'unexpected budget-eight result for {name}')

    print('Verified profile: 7, 6, 6, 5, 5, 5, 5, then 4 through budget 15.', flush=True)


if __name__ == '__main__':
    main()
