# Hunt 6 · Lean check of the dodecahedral witness

This is a Lean 4.19.0 formalization of the Hunt 6 instance with the seven XOR pairs specified in `Dodecahedral-extended.json`. The variable numbering follows the 30 ordered graph edges and then the seven fresh XOR outputs. The unique charged vertex is vertex 0.

`Resolution.lean` defines ordinary resolution with a width bound. Clause masks represent positive and negative literal sets separately. Resolution deletes only the selected pivot literal from each parent. The initial clauses are constructed in Lean from the incidence list and the XOR definitions. Lean checks that the graph edge set is the generalized Petersen graph `GP(10,2)` and that the seven pairs form a matching on the original edge variables.

`Witness.lean` has one derivability theorem for each of the 439 saved lines, comprising 108 input clauses and 331 resolution steps. The theorem `Hunt6.dodecaSevenPairsWidthFour` derives the empty clause at width 4.

`LowerBound.lean` checks a 469-clause family containing every input clause, closed under width-3 resolution, and omitting the empty clause. The check includes tautological resolvents. `Closure.lean` proves that any width-bounded derivation stays in a verified closed family. The theorem `Hunt6.dodecaSevenPairsExactWidthFour` therefore gives exact width 4 for this fixed seven-pair instance and charge.

`CutPair.lean` proves the local counting inequality used by the six-pair search. Pairing two edge variables can save one position in the parent-support union exactly when their two-bit cut memberships coincide and are nonzero. The file also proves the summed inequality for a list of paired edges. The coverage and outcomes of the full matching census remain computational results from Hunt 6.

## Replay

With Lean 4.19.0 and Python 3.9 or newer available, run from the extracted directory.

```sh
python3 replay.py
```

For the saved refutation alone, run `python3 replay.py --upper-only`. Use `--lean /path/to/lean` to select a standalone Lean installation. The replay regenerates the Lean certificate source from the bundled data and checks that it matches the saved source before invoking Lean. The width‑3 check runs in parallel batches by pivot. Use `--jobs 1` for a serial run.

The generators propose proof data. Lean checks axiom membership, pivot signs, resulting clauses, and width bounds. The result of `#print axioms Hunt6.dodecaSevenPairsExactWidthFour` lists only the standard Lean axioms `propext` and `Quot.sound`.
