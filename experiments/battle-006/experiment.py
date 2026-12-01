"""Train graph-dependent XOR selection rules and score exact held-out probabilities."""

import argparse
import csv
import gzip
from itertools import combinations, groupby
import json
from pathlib import Path
from statistics import fmean


RULES = ('all', 'cross>=1', 'cross>=2', 'cross=1', 'cross=2', 'opposite-square',
         'endpoint-distance=2', 'endpoint-distance>=3', 'two-triangle-edges',
         'one-triangle-edge', 'no-triangle-edge', 'two-square-edges', 'no-square-edge')
FEATURES = ('triangle-free', 'triangle-vertex-percent', 'square-vertex-percent',
            'bridges', 'diameter', 'opposite-square-percent')
BUDGETS = (1, 4, 8)
popcount = getattr(int, 'bit_count', lambda mask: bin(mask).count('1'))


def distances(neighbors, start, removed=None):
    dist = {start: 0}
    queue = [start]
    for a in queue:
        for b in neighbors[a]:
            if b not in dist and (removed is None or (min(a, b), max(a, b)) != removed):
                dist[b] = dist[a] + 1
                queue.append(b)
    return dist


def geometry(n, edges):
    neighbors = [set() for _ in range(n)]
    for a, b in edges:
        neighbors[a].add(b)
        neighbors[b].add(a)
    separation = [distances(neighbors, a) for a in range(n)]
    tri_vertices = {a for a in range(n) if any(b in neighbors[c] for b, c in combinations(neighbors[a], 2))}
    tri_edges = [bool(neighbors[a] & neighbors[b]) for a, b in edges]
    sq_vertices, sq_edges = set(), set()
    for i, (a, b) in enumerate(edges):
        for x in neighbors[a] - {b}:
            for y in neighbors[b] - {a, x}:
                if y in neighbors[x]:
                    sq_vertices.update((a, b, x, y))
                    sq_edges.add(i)
    bridges = sum(len(distances(neighbors, a, (min(a, b), max(a, b)))) < n for a, b in edges)
    masks = {key: 0 for key in (*RULES, 'disjoint')}
    for j, (i, k) in enumerate(combinations(range(len(edges)), 2)):
        bit = 1 << j
        masks['all'] |= bit
        a, b = edges[i]
        c, d = edges[k]
        if len({a, b, c, d}) < 4:
            continue
        masks['disjoint'] |= bit
        ac, ad, bc, bd = c in neighbors[a], d in neighbors[a], c in neighbors[b], d in neighbors[b]
        crosses = ac + ad + bc + bd
        near = min(separation[g][h] for g, h in ((a, c), (a, d), (b, c), (b, d)))
        triangles = tri_edges[i] + tri_edges[k]
        square_i, square_k = i in sq_edges, k in sq_edges
        for key, included in zip(RULES[1:], (crosses >= 1, crosses >= 2, crosses == 1, crosses == 2,
                                            (ac and bd) or (ad and bc), near == 2, near >= 3,
                                            triangles == 2, triangles == 1, triangles == 0,
                                            square_i and square_k, not square_i and not square_k)):
            if included:
                masks[key] |= bit
    context = (int(not tri_vertices), len(tri_vertices) * 100 // n, len(sq_vertices) * 100 // n,
               bridges, max(max(row.values()) for row in separation),
               100 * popcount(masks['opposite-square']) // popcount(masks['disjoint']))
    return masks, context


def load(graph_path, outcome_path):
    source = json.loads(graph_path.read_text())
    expected = [i for i, graph in enumerate(source) if graph['width'] == 5]
    records = []
    opener = gzip.open if outcome_path.suffix == '.gz' else open
    with opener(outcome_path, 'rt', newline='') as handle:
        rows = csv.DictReader(handle)
        for graph_id, group in groupby(rows, key=lambda row: int(row['graph_id'])):
            graph = source[graph_id]
            n, edges = graph['n'], graph['edges']
            if graph['width'] != 5:
                raise ValueError('unexpected baseline width')
            pairs = list(combinations(range(len(edges)), 2))
            outcomes = list(group)
            if len(outcomes) != len(pairs):
                raise ValueError(f'incomplete pair data for graph {graph_id}')
            win = 0
            for pos, (row, pair) in enumerate(zip(outcomes, pairs)):
                item = int(row['e1']), int(row['e2'])
                label = int(row['win'])
                if item != pair or label not in (0, 1) or int(row['n']) != n:
                    raise ValueError(f'invalid pair data for graph {graph_id}')
                win |= label << pos
            masks, context = geometry(n, edges)
            eligible = masks['cross>=1'] if context[0] else masks['disjoint']
            if win & ~eligible:
                raise ValueError(f'the structural filter discarded a winning pair on graph {graph_id}')
            first_rates = []
            for name in RULES:
                choices = (masks[name] & eligible) or eligible
                first_rates.append(popcount(choices & win) / popcount(choices))
            records.append({'id': graph_id, 'n': n, 'masks': masks, 'eligible': eligible,
                            'win': win, 'context': context, 'first_rates': first_rates})
    if [r['id'] for r in records] != expected:
        raise ValueError('graph coverage or order mismatch')
    return records


def fit_tree(training, depth, min_leaf=6):
    totals = [sum(record['first_rates'][i] for record in training) for i in range(len(RULES))]
    rank = sorted(range(len(RULES)), key=lambda i: (-totals[i], i))
    tree = {'size': len(training), 'rank': [RULES[i] for i in rank]}
    if not depth or len(training) < 2 * min_leaf:
        return tree
    best_score = totals[rank[0]]
    best_split = None
    for dim, feature in enumerate(FEATURES):
        values = sorted({r['context'][dim] for r in training})
        for threshold in values[:-1]:
            left, right = [], []
            for record in training:
                (left if record['context'][dim] <= threshold else right).append(record)
            if min(len(left), len(right)) < min_leaf:
                continue
            score = sum(max(sum(r['first_rates'][i] for r in side) for i in range(len(RULES)))
                        for side in (left, right))
            if score > best_score + 1e-12:
                best_score = score
                best_split = dim, feature, threshold, values[0], values[-1], left, right
    if best_split is not None:
        dim, feature, threshold, low, high, left, right = best_split
        tree.update(feature=feature, dim=dim, threshold=threshold, trained_min=low, trained_max=high,
                    left=fit_tree(left, depth - 1, min_leaf), right=fit_tree(right, depth - 1, min_leaf))
    return tree


def route(tree, context):
    while 'feature' in tree:
        value = context[tree['dim']]
        if not tree['trained_min'] <= value <= tree['trained_max']:
            return tree['rank'], True
        tree = tree['left' if value <= tree['threshold'] else 'right']
    return tree['rank'], False


def tier_masks(record, names, allowed):
    remaining = allowed
    for name in names:
        tier = record['masks'][name] & remaining
        if tier:
            yield tier
            remaining ^= tier
    if remaining:
        yield remaining


def hit_probability(record, tiers, budget):
    miss = 1.0
    for tier in tiers:
        n = popcount(tier)
        hits = popcount(tier & record['win'])
        attempts = min(n, budget)
        for offset in range(attempts):
            if offset >= n - hits:
                return 1.0
            miss *= (n - hits - offset) / (n - offset)
        budget -= attempts
        if not budget:
            break
    return 1.0 - miss


def tree_one(record, tree):
    rank, _ = route(tree, record['context'])
    tier = next(tier_masks(record, rank, record['eligible']))
    return popcount(tier & record['win']) / popcount(tier)


def evaluate(records, tree, global_tree):
    rows = []
    for record in records:
        masks = record['masks']
        adaptive, fallback = route(tree, record['context'])
        policies = {
            'uniform': (['all'], masks['all']),
            'disjoint': (['disjoint'], masks['all']),
            'legacy-cross>=2': (['cross>=2', 'disjoint'], masks['all']),
            'structural-filter': ([], record['eligible']),
            'trained-global': (global_tree['rank'], record['eligible']),
            'adaptive': (adaptive, record['eligible']),
        }
        row = {'graph_id': record['id'], 'n': record['n'], 'winning_pairs': popcount(record['win']),
               'eligible_pairs': popcount(record['eligible']), 'all_pairs': popcount(masks['all']),
               'triangle_free': record['context'][0], 'out_of_range': int(fallback),
               'first_rule': next(name for name in adaptive if masks[name] & record['eligible'])}
        for name, (rank, allowed) in policies.items():
            tiers = list(tier_masks(record, rank, allowed))
            for budget in BUDGETS:
                row[f'{name}@{budget}'] = hit_probability(record, tiers, budget)
        rows.append(row)
    return rows


def scores(rows):
    if not rows:
        raise ValueError('empty score set')
    return {key: fmean(row[key] for row in rows) for key in rows[0] if '@' in key}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('graphs', type=Path)
    parser.add_argument('outcomes', type=Path)
    parser.add_argument('output', type=Path)
    options = parser.parse_args()
    records = load(options.graphs, options.outcomes)
    train = [r for r in records if r['n'] <= 12]
    validation = [r for r in records if r['n'] == 14]
    test = [r for r in records if r['n'] == 16]
    trees = [fit_tree(train, depth) for depth in range(4)]
    validation_scores = [fmean(tree_one(r, tree) for r in validation) for tree in trees]
    best_depth = max(range(4), key=lambda depth: (validation_scores[depth], -depth))
    output = options.output
    output.mkdir(parents=True, exist_ok=True)
    frozen = {'training_orders': [6, 8, 10, 12], 'validation_order': 14, 'test_order': 16,
              'training_graphs': len(train), 'validation_graphs': len(validation), 'test_graphs': len(test),
              'validation_one_try_by_depth': validation_scores, 'selected_depth_limit': best_depth,
              'global': trees[0], 'adaptive': trees[best_depth]}
    (output / 'model.json').write_text(json.dumps(frozen, indent=2) + '\n')
    assessment = evaluate(test, trees[best_depth], trees[0])
    with (output / 'heldout.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(assessment[0]))
        writer.writeheader()
        writer.writerows(assessment)
    winnable = [r for r in assessment if r['winning_pairs']]
    triangle_free = [r for r in assessment if r['triangle_free']]
    summary = {'all_graphs': scores(assessment), 'winnable_graphs': scores(winnable),
               'triangle_free_graphs': scores(triangle_free), 'n_test': len(assessment),
               'n_winnable': len(winnable), 'n_triangle_free': len(triangle_free),
               'out_of_range': sum(row['out_of_range'] for row in assessment),
               'selected_first_rules': {name: sum(row['first_rule'] == name for row in assessment)
                                        for name in RULES},
               'successful_pairs': sum(r['winning_pairs'] for r in assessment),
               'pairs': sum(r['all_pairs'] for r in assessment),
               'pairs_after_structural_filter': sum(r['eligible_pairs'] for r in assessment)}
    (output / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
