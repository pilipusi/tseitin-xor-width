# Umbreon Battle 009 · Find a proof or rule out every pair

On a 4,096-vertex prism, Umbreon found a pair of edge variables whose XOR reduces resolution width from 5 to 4. Its ordinary resolution proof takes **40,967 inferences**. Rewiring just two edges leaves 2,044 pairs that pass a local square test. Umbreon rules out all of them with one vertex that lies on zero squares.

Run the two cases side by side with Python 3.9 or newer, from the repository root.

```sh
python3 experiments/battle-009/run.py demo --order 4096
```

```text
prism (4096 vertices) — Winning pair (420, 5921). Checked 40,967 ordinary resolution inferences ending in the empty clause, maximum width 4.
prism-rung-rung-switch (4096 vertices) — No winning pair. Vertex 615 lies on 0 squares. Every ladder of this order requires two.
```

## What gets checked

The input is an edge list for a connected, simple, triangle-free cubic graph. Vertex 0 has charge one by default. A trial retains the original Tseitin clauses and adds the four clauses defining one fresh variable as the XOR of two distinct edge variables. Width counts the fresh variable. The task is to find a pair that permits a refutation of width at most four, or to rule out every such pair.

- **Positive certificate.** Umbreon follows a cycle of edge pairs around the graph, sums the two vertex equations in each column and compiles these parity steps into ordinary resolution. The literal checker reconstructs the CNF from the input, resolves the specified parents on each pivot, checks each clause's width and requires the empty clause at the end. It can check the ordinary trace using only the graph, chosen pair and charge. [Certificate builder and literal verifier](certificate.py)
- **Negative certificate.** The single-pair classification implies that a graph with a win must be a prism or Möbius ladder. At order ten or above, every square in either ladder goes around two adjacent columns, so every vertex lies on exactly two squares. The checker validates the graph and reconstructs every square through the reported vertex by intersecting the neighbor sets for each pair of its neighbors. One vertex with a different count rules out every pair. At smaller orders the finder examines the transport components directly. [Defect verifier](negative.py) · [Classification proof](../battle-008/README.md)
- **Search cost.** Treat each original edge as a possible rung. Its two other incident edges at each end give two reversible exchanges between pairs. Exactly $2m$ exchanges suffice to build the transport graph for a cubic input with $m$ edges. The finder removes paths and reads the winners from the remaining cycles. On the 4,096-vertex prism it enumerated **12,288 exchanges** for **18,871,296 possible pairs** and returned **all 2,048 winners**. Both the finder and construction of one proof use linear time and space under usual hash-table assumptions. The exchange count measures structural work. [Finder](hunter.py)

## Benchmark results

The finder receives only the relabeled edges. The table counts complete sets of winning pairs. The local rule selects opposite edges of a square when each selected edge belongs to exactly one square. The stronger square screen keeps those candidates only if every vertex belongs to exactly two squares.

| Input | Graphs | Verified winning pairs | Local rule proposals | Local rule hits | Stronger screen hits |
|---|---:|---:|---:|---:|---:|
| Intact prisms and Möbius ladders | 18 | 8,190 | 8,190 | 8,190 | 8,190 |
| Two-edge switches of those ladders | 18 | 0 | 8,127 | 0 | 0 |
| Seeded Hamiltonian controls | 6 | 0 | 14 | 0 | 0 |
| Cube and $K_{3,3}$ | 2 | 30 | 0 | 0 | 0 |

The stronger screen matched every pair decision on the 42 graphs of order at least 20. The cube and $K_{3,3}$ each admit several choices of ladder columns. Umbreon recovered their 12 and 18 winners, respectively, and produced a proof for each column representation. Across the panel it matched the expected pair sets on **44 of 44 graphs**, checked **27 ordinary refutations** (one per transport cycle), and verified a square defect on **all 24 negative graphs**. Rotating the starting pair on a cycle supplies the construction for any other winner on that cycle. [Per-graph results](results.json) · [Square comparison](local_rule.py)

The nine structured orders are 20, 42, 64, 128, 256, 512, 1,024, 2,048 and 4,096. Each has a prism, a Möbius ladder and a two-edge switch of each. The positive labels track the two rail edges at each column boundary before the vertex and edge IDs are shuffled. At these orders each rung belongs to two squares and each rail to one, which makes the column system unique. Negative labels require a square-count defect. The six additional order-20 controls come from a Hamilton cycle plus a seeded perfect matching, conditioned on triangle-freeness and a square defect. This designed panel tests sensitivity to specific changes. Order 20 has fresh labels and overlaps graph families studied in Battle 007. [Generator and seeds](challenge.py) · [Earlier switch study](../battle-007/README.md)

**Independent small-case check.** On all 12 inputs through order 20, the pre-existing C++ solver saturated ordinary signed clauses at width four for every unordered pair, including incident pairs. All **4,452 decisions** agreed, including 50 wins. At larger orders the comparisons use construction labels, replayed positive proofs and verified structural obstructions. [Literal solver](../battle-006/literal/search.cpp) · [Benchmark driver](benchmark.py)

## Reproduce or try another graph

Run the full benchmark with Python 3.9+ and a C++20 compiler. The replay checks the saved results and regenerates both 20-vertex example certificates. The demo and individual checks require only Python.

```sh
cd experiments/battle-009
python3 run.py replay
python3 run.py check example-capture.json
python3 run.py check example-defect.json
```

**Lean replay of the saved capture.** Lean 4.19.0 checked the 207 ordinary resolution inferences for pair `(10, 22)` on the 20-vertex prism. The resulting theorem `Battle009.captureWidthFour` derives the empty clause at width at most four from the encoded formula. Its only reported axiom is `propext`. To replay it, run the following from the same directory with Lean 4.19.0 on your path. [Kernel-check script](lean_check.py) · [Saved capture](example-capture.json)

```sh
python3 lean_check.py
```

For a new input, provide a JSON object containing an `edges` array of two-integer arrays. Number the vertices from zero to $n-1$. Edge IDs are their positions in the array. The graph in either saved example is a valid input. This command places the single odd charge on vertex 7 and writes the proof to a new file.

```sh
python3 run.py hunt example-capture.json --charge 7 --save my-proof.json
python3 run.py check my-proof.json
```
