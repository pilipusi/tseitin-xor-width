# Structural lemmas for one XOR pair

## A necessary condition on triangle-free cubic graphs

**Theorem.** Let \(G=(V,E)\) be a connected simple triangle-free cubic graph. Encode an odd-charge Tseitin contradiction in CNF, and adjoin one definition \(z=x_a\oplus x_b\) for distinct edges \(a,b\in E\). If the resulting formula has an ordinary resolution refutation of width at most four, the two edges are disjoint and there is an edge of \(G\) from an endpoint of \(a\) to an endpoint of \(b\).

## Bounded parity addition

A parity equation is encoded by all clauses that forbid individual assignments of the wrong parity to its support. For equations of supports \(A,B\), bounded parity addition is allowed when \(A\cap B\ne\varnothing\) and \(\lvert A\cup B\rvert\le w+1\). It produces their sum, of support \(A\mathbin{\triangle}B\).

To see soundness at resolution width \(w\), fix a falsifying assignment of the sum and choose a variable in \(A\cap B\) as pivot. For each assignment to the other shared variables, the two parents force opposite pivot values. The corresponding input clauses resolve to a clause of width at most \(\lvert A\cup B\rvert-1\). Resolve across choices of the other shared variables to derive the clause forbidding the fixed assignment to \(A\mathbin{\triangle}B\).

For completeness, a clause in a width-\(w\) refutation can be certified by a reachable parity equation with support contained in the clause variables, falsified by the assignment that falsifies the clause. In a nontautological resolution step, a parent certifier omitting the pivot also certifies the child. Otherwise both certifiers force opposite pivot values given the child's falsifying assignment. Their supports meet at the pivot and their union lies in the child variables and pivot. Their allowed sum certifies the child. A tautological parent of a nontautological resolvent can be bypassed because the other parent subsumes the child. The empty clause therefore has a reachable parity certificate \(0=1\).

Write \(S\subseteq V\) for the set of vertex equations present in a parity sum, and \(t\in\{0,1\}\) for whether the definition is present. The support before adding that definition is \(\delta(S)\). The contradictory equation \(0=1\) has \(S=V\) and \(t=0\). The fresh coordinate rules out \(t=1\) at zero support, and connectedness together with odd total charge forces \(S=V\).

## Incident pairs

If \(a,b\) share a vertex \(v\) with third edge \(c\), substitute the literal \(x_c\oplus\chi(v)\) for \(z\). The definition clauses become existing axioms at \(v\), and all original clauses are unchanged. This substitution preserves refutation width. In detail, for each substituted nontautological proof line, derive a subclause of that line. If a parent becomes tautological while the substituted child stays nontautological, the parent must have acquired a complementary pair on the image of the pivot with one sign in its nonpivot part. Its other parent's substituted clause then lies inside the child. If both parents stay nontautological, retain any available parent subclause that omits its pivot sign, or resolve the two subclauses on the pivot. In either case the result is a subclause of the substituted child. The empty clause is its own only subclause.

It suffices below to consider disjoint pairs.

## The unextended width-four closure

Ignoring the zero equation \(0=0\), which supplies no pivot, the reachable vertex labels in the unextended formula consist precisely of the singletons and the two-element sets inducing an edge. A singleton cut has size three and an adjacent-pair cut has size four. Adjacent singletons generate the corresponding adjacent pair. To check closure, consider distinct labels in this family.

- Two singleton cuts intersect only for adjacent vertices. Their sum is the corresponding adjacent pair.
- A singleton within an adjacent pair shares two cut edges with that pair, and their sum is the other singleton. A singleton outside the pair shares at most one cut edge, since two would give a triangle. The outside case has union size at least six.
- Two adjacent pairs sharing one vertex have just one common cut edge, namely the third edge at the shared vertex. An edge between their two other vertices would give a triangle. Their cut union has size seven.
- For disjoint adjacent pairs, the common cut edges are the edges joining the pairs. They form a matching between the pairs, since two at the same endpoint would form a triangle. There are at most two common edges, and the union has size at least six.

Identical labels cannot produce \(0=1\). The two copies have the same charge parity. Thus the width-four unextended closure cannot refute the formula.

## The first line outside the closure

Suppose a one-definition width-four derivation reaches the contradiction. Consider its first line whose vertex label lies outside the family consisting of \(\varnothing\), singletons, and adjacent pairs. An empty parent label would leave the other parent's label unchanged, so both parent labels \(S,T\) are singletons or adjacent pairs. Let the parent cuts be \(A=\delta(S)\) and \(B=\delta(T)\).

If \(A,B\) intersect and their union has size at most five, their sum is already in the unextended closure. If \(A,B\) are disjoint, each has size at least three. In either case a putative first new line requires \(\lvert A\cup B\rvert\ge6\).

For each edge \(e\), record its two membership bits in \(A,B\) as a vector \(\alpha_e\). Let \(\tau\) be the two bits recording whether each parent uses the definition. The extension changes the pair's patterns to \(\alpha_a\oplus\tau,\alpha_b\oplus\tau,\tau\), the last for \(z\). The pair reduces the support union by at most one. It saves one precisely when both original patterns are the same nonzero pattern and \(\tau\) equals that pattern. Indeed \(\tau=0\) changes nothing, and with \(\tau\ne0\) the new union already contains \(z\), so saving requires both original coordinates to disappear.

Consequently the original cut union has size exactly six, with \(a,b\) in one common nonzero membership class. The cuts intersect. If the original cuts were disjoint, replacing the two pair coordinates by \(z\) in their common one-parent class would leave the augmented cuts disjoint, violating the addition rule.

There are just two ways to get an intersecting union of size six from the unextended family.

1. **An outside singleton and an adjacent pair.** They have one common cut edge, so the shared class cannot contain the definition pair. The two edges in the singleton-only class share the singleton vertex, so cannot form a disjoint pair. The adjacent-pair-only class has three edges. One meets the endpoint next to the singleton, and two meet the other endpoint. A disjoint choice must take one from each side. The adjacent pair's internal edge joins endpoints of the two chosen edges.
2. **Two disjoint adjacent pairs.** They have exactly two common cut edges. These common edges form a matching between the two vertex pairs, so together with the two internal edges they make a four-cycle. If the XOR definition uses the shared class, either internal edge joins endpoints of the chosen edges. A class belonging to just one parent has two edges leaving the four-cycle, one at each endpoint of that parent's internal edge. That same internal edge connects endpoints of the chosen edges.

Every possibility gives a cross-edge, as claimed.

## A redundant pair in any cubic graph

**Theorem.** Let \(G\) be a connected simple cubic graph whose baseline Tseitin width exceeds four. Two disjoint edges with at least three cross-edges cannot yield a width-four refutation when their XOR is defined.

The four endpoints induce five edges if there are three cross-edges, making a diamond \(K_4-e\). Four cross-edges would give \(K_4\), whose cubic vertices have no other neighbors. Connectedness would then make \(G=K_4\), whose baseline width is at most four. One width-four derivation for \(K_4\) combines two adjacent singletons, adds a third vertex to obtain a triangle equation, then adds the last singleton.

Let \(D\) be the diamond vertex set in the three-cross-edge case. The diamond has two boundary variables \(y_1,y_2\), since two of its vertices have one edge leaving \(D\) and the other two have none. Its boundary parity \(y_1\oplus y_2=\chi(D)\) has a width-four derivation using only the diamond's vertex equations. First sum two adjacent vertex equations in one of its triangles, then add the third triangle vertex. These two additions have support union sizes five and five. The remaining diamond vertex meets the triangle cut in two edges, and adding it has support union size four.

The relevant reduction applies to any connected region \(S\) with two boundary edges whose boundary parity has a width-\(w\) derivation from the vertex equations of \(S\). Take the surviving boundary variable to be \(y_1\), and substitute \(y_2=y_1\oplus\chi(S)\). Choose a spanning tree of \(G[S]\) and set every internal edge off that tree to zero. Eliminate leaves of the tree in order, using each leaf equation to set its incident remaining tree edge. The root equation is guaranteed by the prescribed boundary parity because summing all equations of \(S\) cancels the internal edges. Every solved variable is an affine function of \(y_1\), hence a literal or a constant. If both inputs of the definition are internal or boundary edges of \(S\), their XOR likewise is a literal or a constant of \(y_1\), so substitute this function for the fresh variable too.

After substitution the clauses inside \(S\) and the definition clauses are tautologies or satisfied by a true literal. The width-preserving substitution argument for incident pairs extends to constants. If the pivot maps to true or false, keep the parent with the false pivot sign, which disappears under substitution. Its remaining literals are contained in the substituted child. Thus a width-\(w\) augmented refutation gives a width-\(w\) refutation using the substituted exterior clauses.

Every nontautological substituted exterior clause is derivable at width \(w\) from the original formula. If it was affected by \(y_2\), resolve its original clause on \(y_2\) against the clause of the derived boundary parity that replaces the \(y_2\) literal with the appropriate \(y_1\) literal. This does not increase width and also works when both boundary variables occur in the same original clause. Exterior clauses not using \(y_2\) are already present. This lifts the reduced refutation to width \(w\) without the definition.

Applying the reduction with \(S=D\) and \(w=4\) contradicts the assumed baseline width. Both inputs of a cross-three pair are internal to \(D\).

## An infinite family where one pair suffices

**Theorem.** An \(m\)-column circular ladder, with a straight or twisted wraparound, has Tseitin width five for every \(m\ge4\). Defining the XOR of the two parallel rails across any one column boundary gives exact width four.

There are two vertices in each column, joined by a rung. Two rails join each column to the next. At the final boundary, the rails either preserve or swap the two positions when returning to the first column. These graphs are the prism and the Möbius ladder. For \(m\ge4\) neither has a triangle.

Sum the two initial vertex equations in each column to get a four-rail parity equation \(B_i\). The two supports meet at the rung and their union has size five, so the column equations are available at width four. Without a definition, an interval of columns has two rails at each boundary. Joining it to the next column cancels the two rails at the advancing boundary. The union has size at most six, so the unextended contradiction is derivable at width five. The triangle-free width-four closure argument gives the matching lower bound.

Let \(a,b\) be the two rails between columns \(0\) and \(1\), and define \(z=x_a\oplus x_b\). Add the definition equation to \(B_1\), replacing \(a,b\) by \(z\) at union size five. Hold that boundary in place and append columns \(2,\ldots,m-1\) in order. A three-variable prefix equation and a four-variable column equation share the two advancing rails, giving union size five. Their sum again has width three, with the fixed \(z\) coordinate and the next two rails. At the end, compress \(B_0\) at \(a,b\) in the same way. The two remaining supports coincide, and their sum is the empty support with odd right-hand side. The permutation of the endpoints at the twisted wraparound does not change any of these support counts.

Width three is impossible for this extended instance. Distinct vertex supports intersect in at most one edge, and the definition's inputs are disjoint, so its support intersects each vertex support in at most one edge. All seeds have size three. No two seeds can start a bounded addition with nonempty intersection and union size at most four. Thus the exhibited width-four refutation is optimal.
