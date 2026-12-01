# Umbreon Battle 006 · Adaptive XOR-pair selection

This experiment measures how to select one XOR definition for a Tseitin contradiction on a connected simple cubic graph of baseline resolution width 5. A trial picks an unordered pair of original edges, adds one fresh XOR variable, and asks whether the augmented formula has a width‑4 refutation. Multiple attempts try different one-pair formulas without accumulating definitions.

## Held-out results

The exact search labeled 779,175 trials on 2,937 graphs. The split used 69 graphs of orders 6–12 for training, 334 graphs of order 14 for model selection, and all 2,534 eligible graphs of order 16 as the held-out test. There were 11,860 winning choices out of 699,384 test pairs. Exactly 939 test graphs had any winning pair.

The table reports the expected probability of finding a refutation averaged equally over the 2,534 held-out graphs. Each attempt samples uniformly without replacement within the current rule's candidate tier. Once a tier is exhausted the policy moves to its next rule. The probabilities come from the exhaustive labels and the exact sampling distribution.

| Selection policy | 1 try | 4 tries | 8 tries |
|---|---:|---:|---:|
| Uniform pairs | 1.70% | 6.22% | 11.13% |
| Disjoint pairs first | 2.05% | 7.39% | 12.95% |
| Battle 005 rule with fallback | 7.88% | 20.32% | 26.97% |
| Structural filter with uniform sampling | 2.06% | 7.41% | 12.97% |
| Trained global ranking | **13.91%** | 27.48% | 29.29% |
| Adaptive ranking | 12.93% | **27.80%** | **31.83%** |

The global ranking led on the first attempt. The adaptive ranking gained 2.54 percentage points by the eighth attempt. Among the 939 test graphs with a winner, the eight-try probabilities were 79.04% and 85.89%, respectively. The 1,595 test graphs without a winning pair cap the performance of any one-definition selector.

The Battle 005 rule starts with disjoint pairs connected by at least two cross-edges, then tries remaining disjoint pairs. The global and adaptive policies both apply the same proven structural filter before ranking. On training graphs, the learner ranks 13 pair classes by macro-average one-try success. The adaptive version learns a shallow tree over six graph features and uses the broader node's ranking when a split feature is outside its training range. Order 14 selected the tree depth using one-try performance. The selected tree splits at 50% triangle-vertex coverage. Its two leaves put opposite edges of a square and pairs with neither edge in a triangle first, respectively. The second leaf was fitted on six training graphs. The rankings were frozen before held-out scoring. These are finite graph-benchmark results at fixed attempt budgets.

## A structural result

On a connected simple triangle-free cubic graph, a winning one-pair width‑4 extension must use disjoint edges with at least one cross-edge between their endpoints. The proof uses the first parity line whose vertex set leaves the unextended width‑4 closure. A separate reduction rules out pairs with three or more cross-edges when the baseline width exceeds 4. [Mathematical proofs](structural-lemmas.md)

Only 11 of the 385 triangle-free graphs had a winning pair. All 11 were prisms or Möbius ladders, and all 86 winning pairs were parallel rails across a column boundary in some ladder representation. This classification is finite. A constructive proof covers every straight or twisted circular ladder with at least four columns and gives exact widths 5 before the extension and 4 after pairing those rails. [Isomorphism audit](results/ladder_audit.json)

In the triangle-containing order-16 graphs, 2,178 winning pairs had no cross-edge and 6,848 had exactly one. Lean verified a 231-line no-cross-edge example on graph 627, with edge indices `(0,21)`. [Lean counterexample](literal/certificate/NoCross.lean)

## Reproduce the computation

The data file contains the graph IDs and exact pair labels. The underlying graph census is the stored `cubic_4_to_16_widths.json` array. A graph ID is its zero-based position in that array. The labeler independently confirms width 5 for each selected baseline. To retrain, freeze the model, and regenerate the held-out results using Python 3.9 or newer, run

```sh
python3 experiment.py cubic_4_to_16_widths.json outcomes.csv.gz replayed
```

To rebuild the exact labels with a C++20 compiler and replay the separate Python parity checker, run

```sh
python3 label_trials.py --output replayed-outcomes.csv
python3 audit_labels.py --input replayed-outcomes.csv
```

Results are in `results/`. The dataset labels are based on bounded parity saturation. The included proof of equivalence to ordinary resolution explains the decision rule. The independent clause solver applies signed-literal resolution directly and agreed on all 4,968 pairs across 18 held-out graphs. [Ordinary resolution audit](literal/README.md)

The saved ordinary refutation for held-out graph 4650 at pair `(9,13)` has 235 proof lines. Lean 4.19.0 verified `Battle006.heldOutWidthFour`. To rerun it, use

```sh
cd literal/certificate
lean -o Resolution.olean Resolution.lean
LEAN_PATH=. lean HeldOut.lean
LEAN_PATH=. lean NoCross.lean
```
