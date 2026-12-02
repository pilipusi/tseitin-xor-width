# Exactly when one XOR pair reaches width four

Let $G$ be a connected simple triangle-free cubic graph with an odd total vertex charge. Retain all of its Tseitin clauses and add one definition $z=x_a\oplus x_b$ for distinct original edges $a,b$. Width means ordinary resolution width and counts literals on $z$.

**Theorem.** A pair reaches width four exactly when it lies in a cyclic component of the pair transport graph. Consequently the graphs that admit such a pair are exactly the prisms and Möbius ladders. Their baseline width is five, and the winning augmented instances have exact width four.

The previous transport argument classifies cyclic components, constructs their refutations, and rules out a path with four distinct exterior endpoints. The proof below handles both ways the ends of a path can overlap and the case where both overlaps occur. [Transport lemmas](../battle-007/transport.md)

## Contraction across at most three boundary edges

Let $S$ be a connected vertex set with $1\leq k=|\delta(S)|\leq 3$. Suppose the XOR inputs are either internal edges of $S$ or its boundary edges. Replace the equations of $S$ and the definition by the single parity equation on the boundary with right-hand side $\chi(S)$. Call its new vertex the marker. This transformation cannot increase minimum refutation width.

To see this, consider assignments to the boundary that satisfy the marker equation. Set the internal edges off a spanning tree to zero and solve the tree-edge variables by eliminating leaves. At the root, the last vertex equation holds because summing the vertex equations cancels all internal edges. Each solved variable is an affine parity of a subset of the $k$ boundary variables. Modulo the marker equation, any such parity can be written as a constant or a single literal. A subset of size at least two has a complement of size at most one, and the marker gives the parity of the full set. The same reasoning expresses the XOR output as a constant or literal. Use these representatives as a simultaneous substitution. The outside clauses remain as they were.

After substitution, every nonsatisfied and nontautological clause from the removed equations or the definition is an axiom of the marker parity. Its literals concern only the boundary variables, and it holds under every satisfying boundary assignment by the construction. A non-tautological clause involving fewer than $k$ distinct boundary variables cannot be implied by the marker parity, since any assignment to fewer than $k$ variables extends to a satisfying one. The full-width clauses it implies are exactly the clauses of its parity encoding.

Substitution by literals and constants preserves a width bound. Induct through the proof, deriving a subclause of each nonsatisfied, nontautological substituted line. For a constant pivot, use the parent whose pivot sign becomes false. For a literal pivot, if a parent image is tautological and the child image is not, the tautology must use the image of the pivot. The opposite sign still occurs among that parent's nonpivot literals, so the other parent image is contained in the child. When both parent images are nontautological, retain a parent subclause omitting its pivot sign or resolve the two subclauses if both keep it. The resulting clause is contained in the substituted child and the width bound still applies. This gives the empty clause for the contracted formula whenever the original augmented formula has a refutation within that bound.

## A region that can grow to a triangle-free contraction

We use regions $S$ with one of three boundary types. The outside graph is always the induced graph on $V(G)\setminus S$, so it is simple and triangle-free. A boundary endpoint means the endpoint outside $S$.

- A unit boundary has one edge.
- A binary boundary has two edges, whose exterior endpoints may coincide.
- A ternary boundary has three edges with distinct exterior endpoints.

From any of these types we can grow $S$ until one of two terminal forms is reached. In every growth step $S$ remains connected and strictly gains vertices.

**Unit boundary.** Add its exterior endpoint to $S$. Its other two edges give a binary boundary.

**Binary boundary with a common endpoint.** Add that endpoint. Its third edge gives a unit boundary.

**Binary boundary with distinct endpoints $u,v$.** If $uv$ is an outside edge, add $u,v$. The two remaining edges form a binary boundary. If $uv$ is absent and $u,v$ have no common outside neighbor, stop. If $uv$ is absent and they have a common neighbor $w$, add $u,v,w$. The three remaining edges leave these vertices for exterior endpoints $\alpha,\beta,\gamma$, respectively. Equality of $\gamma$ with $\alpha$ or $\beta$ would give a triangle in the old exterior. If $\alpha\ne\beta$, the boundary is ternary. If $\alpha=\beta=x$, also add $x$. Its third edge and the edge to $\gamma$ form a binary boundary.

**Ternary boundary with endpoints $u,v,w$.** If there are no edges among them, stop. If there is one edge $uv$, add $u,v$. Their two remaining outside neighbors are distinct because the old exterior is triangle-free. Neither equals $w$, since that would give a second edge among the three endpoints. Together with $w$ they give another ternary boundary. If there are two edges, they form a path. Add all three endpoints. The two path ends each have one remaining outside edge, giving a binary boundary. Three edges would form a triangle and are impossible.

Each continuing step strictly decreases the number of exterior vertices and retains a positive boundary. Thus the process stops in one of the stated terminal forms. Contract the final region using the lemma. For the ternary terminal form, the marker has degree three and no two of its neighbors are adjacent. The contracted graph is connected, simple, cubic, and triangle-free, with the same odd total charge. For the binary terminal form, the marker equation identifies the two boundary variables up to a sign. Apply that substitution and suppress the marker, replacing the boundary edges by the single edge $uv$. Since $u,v$ were nonadjacent and had no common neighbor, the resulting graph is again connected, simple, cubic, and triangle-free. The sign change at one endpoint transfers the marker charge, preserving odd total charge.

An ordinary triangle-free cubic Tseitin contradiction needs width at least five. Its width-four parity closure consists of singleton and adjacent-vertex cuts, apart from the harmless zero equation. This closure excludes the odd contradiction. Both terminal forms therefore exclude a width-four refutation of the original augmented formula. [Ordinary closure proof](../battle-006/structural-lemmas.md#the-unextended-width-four-closure)

## Applying the reduction to overlapping ends

Take a transport path, with disjoint rung columns and terminal rail pairs $P_0$ and $P_\ell$. Use the definition at $P_0$ by transport invariance. Write $S$ for the connected strip of all columns. A terminal rail that meets a strip vertex at its other end must join the two end columns, since every interior column has already used all incident edges. It then belongs to both terminal pairs. They share at most one rail, because the two end states of a path are distinct.

- **A shared rail.** The shared rail is internal to $S$. The two remaining terminal rails form a binary boundary. The exterior endpoints can be equal, which is covered by the binary common-endpoint rule.
- **One repeated exterior endpoint.** Assume all four rails leave $S$. Each terminal pair has distinct exterior endpoints, so a repeated endpoint $x$ occurs once at each end. Add $x$ to $S$. The boundary now consists of the two partner rails and the third edge at $x$. The partner endpoints are distinct because there is only one repeat. The third edge's outside endpoint is neither partner endpoint because either such edge would give a second cross-edge at the corresponding terminal pair, contradicting that it ends a path. This is a ternary boundary with distinct exterior endpoints.
- **Two repeated exterior endpoints.** Add both repeated endpoints to $S$. They cannot be adjacent because that edge would also be a second cross-edge at each end. Each has exactly one remaining outside edge, giving a binary boundary.

In every case both XOR inputs remain internal or on the boundary as the region grows. The contraction obstruction rules out all these paths. The disjoint-exterior case is covered by the earlier open-strip lemma. Consequently only cyclic pairs can win, and the transport-cycle characterization and ladder construction give the converse. With disjoint inputs, width three cannot start a nontrivial parity addition, since all input supports have size three and distinct supports meet in at most one variable. The augmented width is therefore exactly four.

Without the definition, sum the two vertex equations in each ladder column. Joining successive column equations into an interval has parent-support union at most six because the advancing boundary contributes two shared rails. This yields a width-five refutation, and the ordinary triangle-free closure excludes width four. The argument includes the three-column Möbius ladder $K_{3,3}$.

## Independent finite check

The order-18 corpus has 9,212 overlapping path components. Their initial cases are 996 shared rails, 7,694 single repeated exterior endpoints, and 522 double repeated exterior endpoints. The audit tries every choice of common neighbor in the growth rule and verifies that every resulting terminal graph is connected, simple, cubic, and triangle-free. The deterministic first-choice run gives 1,483 binary and 7,729 ternary terminal forms. [Saved audit results](trianglefree18_overlap.json)

From the repository root, run the check with Python 3.9 or newer.

```sh
python3 experiments/battle-008/audit_overlap.py experiments/battle-007/corpus/trianglefree18.json
```
