# Resolution width under one-layer XOR extensions

This repository contains a Lean 4 proof and a reproducible computational census for Tseitin contradictions on cubic graphs. Each extension defines one fresh variable as the XOR of two original edge variables. The input pairs are disjoint, all original clauses remain, and both original and auxiliary literals count toward ordinary resolution width.

## Dodecahedral result

For the dodecahedral graph, the minimum refutation width over all matchings of exactly $k$ XOR pairs is

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7–15 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum width | 7 | 6 | 6 | 5 | 5 | 5 | 5 | 4 |

**Lean proof.** The kernel checked an ordinary 439-line refutation of width 4 for the specified seven-pair matching and a closed family of 469 clauses that rules out width 3 for that instance. It also verified the local cut inequality used in the search. The exact-width theorem uses Lean’s standard `propext` and `Quot.sound` axioms. [Lean sources and replay instructions](lean/README.md)

**Computational census.** The exhaustive matching checks establish that seven pairs are necessary for width 4 on the dodecahedron. The same method rules out halving the width from 8 to 4 on Desargues and Pappus with at most eight pairs. [Census method, certificates, and replay instructions](census/README.md)

## One XOR pair on triangle-free graphs

On a connected simple triangle-free cubic graph with odd total charge, one XOR pair yields width 4 exactly when the pair belongs to a transport cycle. The underlying graphs are precisely prisms and Möbius ladders. The proof settles open transport paths by growing a region with a boundary of at most three edges and reducing it to an unextended triangle-free cubic instance. [Full classification and overlap proof](experiments/battle-008/README.md)

## Experiments

Battle 006 evaluates static and adaptive one-pair selection on held-out cubic graphs. It includes 779,175 exact trial labels, a direct resolution audit, Lean-checked witnesses, and proofs of structural rules for selecting XOR pairs. [Battle 006 results and replay](experiments/battle-006/README.md)

Battle 007 checks every connected simple triangle-free cubic graph at order 18 and tests labeled one-switch variants of ladders through order 40. [Battle 007 corpus and replay](experiments/battle-007/README.md)

Umbreon also decides whether a Boolean formula has a satisfying assignment. On two 17,884-clause circuit formulas it correctly answered SAT and UNSAT, keeping at most 28 rows of partial assignments at a time. The experiment explains when this memory saving works and includes independent checks of both verdicts. [Decision experiment and replay](experiments/umbreon-decision/README.md)

## Reproduce

Check the Lean proof using Lean 4.19.0 and Python 3.9 or newer.

```sh
cd lean
python3 replay.py
```

From the repository root, check the census certificates with Python or rerun the exhaustive searches with a C++17 compiler.

```sh
cd census
python3 verify.py
python3 replay.py
```
