import Std

namespace Hunt6

/-- Two bits record whether an edge occurs in each of the two parent cuts. -/
abbrev Pattern := Fin 4

def xorPattern (a b : Pattern) : Pattern :=
  ⟨(a.val ^^^ b.val) % 4, Nat.mod_lt _ (by decide)⟩

def inUnion (a : Pattern) : Nat := if a = 0 then 0 else 1

def unionBefore (a b : Pattern) : Nat := inUnion a + inUnion b

def unionAfter (a b t : Pattern) : Nat :=
  inUnion (xorPattern a t) + inUnion (xorPattern b t) + inUnion t

def possibleSaving (a b : Pattern) : Nat := if a = b ∧ a ≠ 0 then 1 else 0

theorem cutPairUnionBound (a b t : Pattern) :
    unionBefore a b ≤ unionAfter a b t + possibleSaving a b := by
  revert a b t
  decide

theorem cutPairUnionBoundAttained (a b : Pattern) :
    ∃ t : Pattern, unionBefore a b = unionAfter a b t + possibleSaving a b := by
  let best (x y : Pattern) : Pattern := if x = y ∧ x ≠ 0 then x else 0
  have checked : ∀ x y : Pattern,
      unionBefore x y = unionAfter x y (best x y) + possibleSaving x y := by
    decide
  exact ⟨best a b, checked a b⟩

theorem cutPairsUnionBound (pairs : List (Pattern × Pattern × Pattern)) :
    (pairs.map fun p => unionBefore p.1 p.2.1).sum ≤
      (pairs.map fun p => unionAfter p.1 p.2.1 p.2.2).sum +
      (pairs.map fun p => possibleSaving p.1 p.2.1).sum := by
  induction pairs with
  | nil => decide
  | cons pair rest ih =>
      rcases pair with ⟨a, b, t⟩
      have pairBound := cutPairUnionBound a b t
      simp only [List.map_cons, List.sum_cons]
      omega

#print axioms cutPairUnionBound
#print axioms cutPairUnionBoundAttained
#print axioms cutPairsUnionBound

end Hunt6
