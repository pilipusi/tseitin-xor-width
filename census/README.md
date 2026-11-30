# Hunt 6 · The exact dodecahedral width profile

Let \(W_k\) be the minimum ordinary resolution width of the dodecahedral Tseitin formula after adding exactly \(k\) disjoint one-layer XOR definitions. All original and auxiliary variables count toward width. The computation gives the following profile for every odd charge.

| Pairs \(k\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7–15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Minimum width \(W_k\) | 7 | 6 | 6 | 5 | 5 | 5 | 5 | 4 |

The minimum budget for width 4 is seven. The maximum width ratio is \(7/4\).

## Replay

From the extracted directory, run `python3 replay.py`. The replay uses Python 3.9 or newer and a C++17 compiler, with `c++` as the default. The optional `--jobs` argument sets the number of threads. The replay checks the certificates, graph actions, and census results. `python3 verify.py` checks the saved width certificates by itself and requires only Python.

The five-pair census runs over all 236,657,122 orbits under the 120 graph automorphisms. The six-pair search checks 55,405,330 completions of the necessary partial matchings described below. A full matching may be counted several times if several partial matchings generate it. Both runs found zero refutations. The six-pair calculation includes incident pairs. A separate implementation also found zero refutations among 14,530,793 completions after applying the incident-pair reduction. Its log is in `results/budget6-crosscheck.txt`.

## Why the six-pair search is exhaustive

Every equation derived by adding Tseitin and definition rows has a set \(S\) of contributing vertex rows. Before adding definition rows its support is the cut \(\delta(S)\). When a definition is added, its two input bits toggle and its fresh output bit is set. A cut of size \(d\) can lose at most \(\lfloor d/2\rfloor\) support variables. Each saving uses a disjoint pair with both inputs in the cut. Consequently a parity line of width at most four has an original cut with at most eight edges.

The contradiction \(0=1\) uses all 20 vertex rows. Zero support forces the exclusion of the definition rows because of their fresh output coordinates. Connectedness then forces the chosen vertex set to be empty or all of \(V\), and the odd right-hand side forces all of \(V\). In any width-four parity derivation, the first line with at least ten contributing vertices comes from adding two rows with vertex sets \(S,T\) of size at most nine. Its vertex set is \(S\mathbin{\triangle}T\). The original cuts of both parents and the child have at most eight edges.

To bound the union of the parents' augmented supports, give every original edge its two membership bits in \(\delta(S)\) and \(\delta(T)\). An edge may occur in neither parent, just the first, just the second, or both. If a definition has input membership patterns \(a,b\) and occurs in the parents with pattern \(t\), then the new patterns for the two inputs and fresh output are \(a+t,b+t,t\), with addition modulo two. The contribution to the union is the number of nonzero patterns among those three. The only way to shrink the contribution below its original value is to pair equal, nonzero patterns, which saves one variable. Input disjointness lets these contributions be counted separately.

Thus if the cut union has size \(u\), the matching on original edges must contain at least \(u-5\) disjoint pairs within the three nonzero membership classes. This is necessary because a width-four parity addition requires parent-support union at most five. `filtered.cpp` enumerates the eligible pairs of cuts, generates the required partial matchings within their classes, and keeps a representative of each graph-automorphism orbit. This produces 25 three-pair, 220 four-pair and 547 five-pair representatives. For each representative the program tries every completion to six pairs on unused edges. Transporting the required partial matching by an automorphism transports the full matching and preserves its width. Choosing any contained required partial matching therefore sends each possible refuting six-pair matching to a tested completion.

The expected number of completion checks is independently determined from these counts.

\[
25\binom{24}{6}15+220\binom{22}{4}3+547\binom{20}{2}=55{,}405{,}330.
\]

## Why the closure check decides ordinary width

For parity rows with supports \(A,B\), the search adds their parity sum when \(A\cap B\ne\varnothing\) and \(|A\cup B|\le w+1\). To obtain its ordinary CNF, fix the values of the common variables other than one pivot, then resolve the opposite pivot literals. Each such resolution clause has width at most \(|A\cup B|-1\). Resolving away the fixed common variables gives the desired parity encoding.

For completeness, induct on an ordinary width-\(w\) proof. For every nontautological clause, a row in the closure has support contained among its variables and is falsified by the assignment that falsifies the clause. Seed parity rows provide this property for axioms. A parent row that omits the pivot still works for the resolvent. If both parent rows contain the pivot, they force opposite pivot values on the falsifying assignment to the resolvent. Their support union lies in the resolvent's variables plus the pivot, so their sum is allowed and certifies the resolvent. If resolution against a tautology gives a nontautology, the other parent subsumes the resolvent. Thus the empty clause implies the parity contradiction is present in the closure.

Adding one definition to an already saturated family requires checking only pairs involving at least one new row. The incremental implementation keeps checking such pairs as new rows are appended. A repeated support of opposite parity immediately yields the contradiction, since the two rows sum to \(0=1\). The closure is restored to the saved prefix before the next matching is tested.

## From the checks to the profile

The saved certificates give widths 7, 6, 5 and 4 for the baseline and the one-, three- and seven-pair witnesses respectively. The width-five budget-two census excludes every one- and two-pair orbit. The new width-four results exclude budgets through six. Any matching extends by using two unused edges at a time, and retaining the old clauses preserves an existing refutation.

For the width-four floor, remove an incident definition by identifying its output with the signed literal on the third edge at the common vertex. Its CNF then becomes the existing vertex axioms. Literal identification preserves resolution up to subsumption without raising width. Among the remaining seeds, any distinct three-variable supports share at most one variable. Resolving two such supports has width four. Within a single parity support, resolution gives only tautologies. Hence width three cannot derive a new nontautological clause.

All odd charges have the same widths. The symmetric difference of two such charges is even. Pair its vertices and flip the edge variables along the symmetric difference of paths connecting the pairs. Flip every auxiliary variable by the XOR of the flips of its two inputs. This transports the entire CNF by a literal renaming. In particular, graph automorphisms are valid for the census even when they move the representative charged vertex.

## Budget-eight exclusions for two width-eight graphs

The same search excludes width four for both Desargues and Pappus with at most eight pairs. The first large line uses at least ten contributing vertices for Desargues and at least nine for Pappus. The replay verifies the edge action for each graph, and the baseline certificates give width eight for both graphs. Thus any exact halving on either graph requires at least nine XOR pairs.

These two searches use only nonincident pairs. From any hypothetical smaller refutation, first remove incident definitions by the literal identification above, then add nonincident pairs on unused edges to reach budget eight. Before the final addition at least thirteen edges remain unused, since the smaller graph has 27 edges. Every edge meets at most four others, so at least one nonincident pair is available. The saved independent runs check 136,540,830 Desargues completions and 97,000,657 Pappus completions, with zero refutations in either run.
