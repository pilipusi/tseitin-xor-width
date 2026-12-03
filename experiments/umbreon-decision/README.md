# Umbreon decides SAT on a four-wire circuit

A circuit can be long and still carry very little information from one gate to the next. We encoded a 4,096-gate reversible circuit as **17,884 Boolean clauses on 5,494 variables**. Umbreon received only the clauses and answered two questions about the same circuit. Each formula had clauses of at most three literals.

| Question | Umbreon's verdict | Independent check on all 16 inputs | Peak stored rows |
|---|---|---|---:|
| Does any input return unchanged? | SAT | Exactly one input, `0001` | 28 |
| Does any output differ from its input in the low bit alone? | UNSAT | Zero inputs | 28 |

The second formula changes two literal signs in the final condition. Both use seed `9009` and the same four wires and 4,096 gates, including 1,394 nonlinear Toffoli gates. The independent check runs each four-bit input through the gates directly. It found the unique input in the first row of the table. Wire zero is the rightmost bit. [Circuit generator and simulator](circuits.py) · [Recorded results](results.json)

## What the result means

Imagine pausing the solver between two clauses. Some variables have already appeared for the last time. Others still occur in the unread clauses. If two satisfying partial assignments agree on every variable shared with the unread clauses, then exactly the same future choices work for both. Umbreon can keep a single row for that shared assignment and forget how it got there.

The circuit formulas had at most ten variables shared across any such cut in the chosen order. Only 28 distinct rows were ever needed at once. That is a peak table size. Over the whole satisfiable run, Umbreon examined 467,085 candidate row extensions. The length of the formula and the amount of information that must be carried forward measure different things. [Decision algorithm](decide.py)

**Changing only the clause order can change that cost.** In a separate 64-clause experiment, sixteen variables each had a copy and were linked by equalities around a ring. Closing the ring with equality gives a satisfiable formula. Closing it with inequality gives a contradiction. In both versions, processing all copy constraints first produced a peak of **98,304 rows**. Starting from those same clauses, Umbreon's automatic ordering reduced the peak to **3 rows** and preserved both verdicts. The chooser compares the supplied order with two orders obtained by traversing the connections between clauses and variables. [Ordering code](order.py) · [Ring construction and checks](replay.py)

**Why P versus NP remains open.** If at most $b$ variables are shared at a cut, a table has at most $2^b$ rows. Each next clause introduces at most three variables, so each row needs at most eight candidate extensions. This gives a polynomial-time bound when $b$ stays bounded. On arbitrary formulas $b$ can grow with the input, and the chooser only compares three orders. The experiment establishes exact decisions on these inputs and explains their cost. A polynomial-time guarantee for every 3-SAT input would establish $P=NP$. Width-based dynamic programming is an established approach to structured SAT problems. [Related work by Samer and Szeider](https://arxiv.org/abs/cs/0610174) · [Clay Mathematics Institute on P versus NP](https://www.claymath.org/millennium/p-vs-np/)

## Replay the experiment

From the repository root, run the following with Python 3.9 or newer. Both commands use only the standard library.

```sh
cd experiments/umbreon-decision
python3 replay.py
python3 circuits.py
```

The first command regenerates the results and compares them with the saved file. It checks 1,200 formulas against exhaustive truth tables in two clause orders, with automatic ordering enabled and disabled (4,800 decisions). It also checks 34 circuit cases by direct simulation and eight ring cases by their equality constraints. The second command checks the circuit-to-clause translation on 168 short program and output-condition combinations, including assignments to internal variables.

To try another formula from the same directory, pass a JSON object to the solver. A positive integer denotes a variable and a negative integer its negation. This example asks for at least one of two variables to be true while requiring both to be false, so the verdict is `"satisfiable": false`.

```sh
echo '{"clauses":[[1,2],[-1],[-2]]}' | python3 decide.py
```
