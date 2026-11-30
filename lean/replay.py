"""Regenerate the certificate sources and check them with Lean 4.19.0."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from generate_lower import write_batches


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean', default='lean', help='Lean executable path')
    parser.add_argument('--upper-only', action='store_true', help='check the refutation only')
    parser.add_argument('--jobs', type=int, default=min(4, os.cpu_count() or 1),
                        help='number of parallel width-three pivot batches')
    args = parser.parse_args()
    if not 1 <= args.jobs <= 37:
        parser.error('--jobs must be between 1 and 37')
    lean = str(Path(args.lean).resolve()) if os.sep in args.lean else args.lean

    with TemporaryDirectory(prefix='hunt6-lean-') as directory:
        build = Path(directory)
        env = {**os.environ, 'LEAN_PATH': str(build)}
        generated = [('generate_witness.py', 'Witness')]
        if not args.upper_only:
            generated.append(('generate_lower.py', 'LowerBound'))

        for script, module in generated:
            regenerated = build / f'{module}.lean'
            subprocess.run([sys.executable, str(HERE / script), '--output', str(regenerated)], check=True)
            if regenerated.read_bytes() != (HERE / f'{module}.lean').read_bytes():
                raise ValueError(f'{module}.lean differs from the regenerated certificate')

        subprocess.run([lean, '--version'], check=True, cwd=HERE, env=env)

        def check(module, source=HERE):
            print(f'Checking {module}.lean', flush=True)
            subprocess.run([lean, '-o', str(build / f'{module}.olean'), f'{module}.lean'],
                           check=True, cwd=source, env=env)

        check('Resolution')
        check('Witness')
        if not args.upper_only:
            check('Closure')
            check('CutPair')
            batches = write_batches((HERE / 'extended-4.txt').read_text(), build, args.jobs)
            check('LowerData', build)
            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                list(pool.map(lambda name: check(name, build), batches))
            check('LowerBound', build)


if __name__ == '__main__':
    main()
