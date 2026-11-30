"""Verify exact width certificates, including explicit ordinary refutations.

The proposed closed family is formed from the recorded parity supports, but
the checker directly tests initial-clause coverage and ordinary resolution.
It does not assume correctness of the recorded parity inferences.
"""
import argparse
import json
from pathlib import Path
import time

from verify_parity import expand_and_check, graph_inputs, verify_rows


popcount = getattr(int, 'bit_count', lambda mask: bin(mask).count('1'))
ROOT = Path(__file__).resolve().parent
EXPLICIT = {'Dodecahedral': 'baseline-7.txt',
            'Dodecahedral-extended': 'extended-4.txt'}


def parity_clauses(positive_support, rhs, variables):
    negative = positive_support
    while True:
        if popcount(negative) % 2 != rhs:
            yield (positive_support ^ negative) | (negative << variables)
        if negative == 0:
            break
        negative = (negative - 1) & positive_support


def initial_supports(vertex_count, edges, pairs):
    support = [0] * vertex_count
    for i, (a, b) in enumerate(edges):
        support[a] |= 1 << i
        support[b] |= 1 << i
    return support + [(1 << a) | (1 << b) | (1 << (len(edges) + j))
                      for j, (a, b) in enumerate(pairs)]


def find_subclause(clause, width_mask, variables, candidate):
    if clause in candidate:
        return True
    positive = clause & width_mask
    negative = clause >> variables
    union = positive | negative
    mask = union
    while mask:
        mask = (mask-1) & union
        if (positive & mask) | ((negative & mask) << variables) in candidate:
            return True
    return False


def verify_direct_lower(doc):
    charge = doc['odd_charge_vertex']
    pairs = doc.get('pairs', [])
    edges = doc['edges']
    variables = len(edges) + len(pairs)
    variable_mask = (1 << variables) - 1
    width = doc['width'] - 1
    start = time.monotonic()
    family = {clause for support, coefficients, _ in doc['lower_closure']
              for clause in parity_clauses(support, (coefficients >> charge) & 1, variables)}
    if 0 in family or any(popcount(c) > width for c in family):
        raise ValueError('illegal clause in proposed width closure')
    antichain = set()
    for clause in sorted(family, key=lambda c: (popcount(c), c)):
        if not find_subclause(clause, variable_mask, variables, antichain):
            antichain.add(clause)
    for j, support in enumerate(initial_supports(doc['n'], edges, pairs)):
        for clause in parity_clauses(support, int(j == charge), variables):
            if not find_subclause(clause, variable_mask, variables, antichain):
                raise ValueError('initial clause is not subsumed')
    split = [(c & variable_mask, c >> variables) for c in sorted(antichain)]
    checked_resolvents = 0
    for i, (ap, an) in enumerate(split):
        for j in range(i):
            bp, bn = split[j]
            positive = ap | bp
            negative = an | bn
            shared = positive & negative
            if (not shared or shared & (shared - 1)
                    or popcount(positive | negative) > width + 1):
                continue
            clause = (positive ^ shared) | ((negative ^ shared) << variables)
            if not find_subclause(clause, variable_mask, variables, antichain):
                raise ValueError(f'antichain misses ordinary resolvent {clause}')
            checked_resolvents += 1
    return {'name':doc['name'], 'width':width, 'clauses_in_proposal':len(family),
            'antichain_clauses':len(antichain), 'pairs': len(split)*(len(split)-1)//2,
            'legal_nontautological_resolvents':checked_resolvents,
            'all_resolvents_subsumed':True, 'elapsed_seconds':round(time.monotonic()-start,3)}


def verify_ordinary_trace(doc, path):
    pairs = doc.get('pairs', [])
    variables = len(doc['edges']) + len(pairs)
    mask = (1 << variables) - 1
    initial = {clause for row, support in enumerate(initial_supports(doc['n'], doc['edges'], pairs))
               for clause in parity_clauses(support, int(row == doc['odd_charge_vertex']), variables)}
    lines = []
    for row in path.read_text().splitlines():
        index, left, right, pivot, positive, negative = map(int, row.split())
        if (index != len(lines) or not 0 <= positive <= mask or not 0 <= negative <= mask
                or (positive & negative) or popcount(positive | negative) > doc['width']):
            raise ValueError(f'invalid clause at line {index} of {path.name}')
        if left == right == pivot == -1:
            if (positive | (negative << variables)) not in initial:
                raise ValueError(f'invalid axiom at line {index} of {path.name}')
        else:
            if not (0 <= left < index and 0 <= right < index and 0 <= pivot < variables):
                raise ValueError(f'invalid parent index or pivot at line {index} of {path.name}')
            lp, ln = lines[left]
            rp, rn = lines[right]
            bit = 1 << pivot
            if not (((lp & rn) | (rp & ln)) & bit):
                raise ValueError(f'missing pivot at line {index} of {path.name}')
            if (positive, negative) != ((lp | rp) & ~bit, (ln | rn) & ~bit):
                raise ValueError(f'invalid resolvent at line {index} of {path.name}')
        lines.append((positive, negative))
    if not lines or lines[-1] != (0, 0):
        raise ValueError(f'trace does not end with the empty clause: {path.name}')
    return len(lines)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificates', nargs='*', type=Path,
                        default=sorted((ROOT / 'certificates').glob('*.json')))
    options=parser.parse_args()
    for path in options.certificates:
        doc = json.loads(path.read_text())
        width, charge = doc['width'], doc['odd_charge_vertex']
        supports, _ = graph_inputs(doc['n'], doc['edges'], doc.get('pairs', []), charge)
        verify_rows(doc['lower_closure'], supports, charge, width - 1, True)
        verify_rows(doc['upper_trace'], supports, charge, width, False)
        if path.stem in EXPLICIT:
            lines = verify_ordinary_trace(doc, ROOT / 'ordinary' / EXPLICIT[path.stem])
        else:
            lines = len(expand_and_check(doc['upper_trace'], charge, width))
        print(f'{path.stem}: W={width}, checked {lines} ordinary proof lines', flush=True)
        if path.stem in EXPLICIT or path.stem == 'Petersen' or path.stem.endswith('-quotient'):
            lower = verify_direct_lower(doc)
            print(f"  Direct width-{lower['width']} lower bound: {lower['antichain_clauses']} clauses, "
                  f"{lower['legal_nontautological_resolvents']} legal resolvents checked", flush=True)


if __name__=='__main__':
    main()
