# Resolution width under one-layer XOR extensions

This repository contains a Lean 4 proof and a reproducible computational census for Tseitin contradictions on cubic graphs. Each extension defines one fresh variable as the XOR of two original edge variables. The input pairs are disjoint, all original clauses remain, and both original and auxiliary literals count toward ordinary resolution width.

## Dodecahedral result

For the dodecahedral graph, the minimum refutation width over all matchings of exactly $k$ XOR pairs is

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7–15 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum width | 7 | 6 | 6 | 5 | 5 | 5 | 5 | 4 |

**Lean proof.** The kernel checked an ordinary 439-line refutation of width 4 for the specified seven-pair matching and a closed family of 469 clauses that rules out width 3 for that instance. It also verified the local cut inequality used in the search. The exact-width theorem uses Lean’s standard `propext` and `Quot.sound` axioms. [Lean sources and replay instructions](lean/README.md)

**Computational census.** The exhaustive matching checks establish that seven pairs are necessary for width 4 on the dodecahedron. The same method rules out halving the width from 8 to 4 on Desargues and Pappus with at most eight pairs. [Census method, certificates, and replay instructions](census/README.md)

## Experiments

Battle 006 evaluates static and adaptive one-pair selection on held-out cubic graphs. It includes 779,175 exact trial labels, a direct resolution audit, Lean-checked witnesses, and proofs of structural rules for selecting XOR pairs. [Battle 006 results and replay](experiments/battle-006/README.md)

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
