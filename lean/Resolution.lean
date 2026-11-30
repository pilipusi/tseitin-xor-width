import Std

namespace Hunt6

abbrev Edge := Nat × Nat

/-- Each set bit represents one literal. Opposite signs count separately. -/
structure Clause where
  positive : Nat
  negative : Nat
  deriving DecidableEq, Repr

def bitCount : Nat → Nat → Nat
  | 0, _ => 0
  | vars + 1, mask =>
      if mask == 0 then 0 else (mask % 2) + bitCount vars (mask / 2)

def Clause.width (clause : Clause) (vars : Nat) : Nat :=
  bitCount vars clause.positive + bitCount vars clause.negative

def emptyClause : Clause := ⟨0, 0⟩

def clearBit (mask pivot : Nat) : Nat :=
  if mask.testBit pivot then mask - 2 ^ pivot else mask

/-- Remove the positive pivot from the left and the negative pivot from the right. -/
def resolvent (left right : Clause) (pivot : Nat) : Clause :=
  ⟨clearBit left.positive pivot ||| right.positive,
    left.negative ||| clearBit right.negative pivot⟩

/-- Ordinary resolution over variables `Fin vars`, with a bound on every clause. -/
inductive Derives (vars : Nat) (formula : List Clause) (bound : Nat) : Clause → Prop
  | initial {c : Clause} :
      c ∈ formula → c.positive < 2 ^ vars → c.negative < 2 ^ vars →
      c.width vars ≤ bound → Derives vars formula bound c
  | resolve {left right : Clause} {pivot : Fin vars} :
      Derives vars formula bound left → Derives vars formula bound right →
      left.positive.testBit pivot.val = true → right.negative.testBit pivot.val = true →
      (resolvent left right pivot.val).width vars ≤ bound →
      Derives vars formula bound (resolvent left right pivot.val)

theorem Derives.checkedStep {vars bound : Nat} {formula : List Clause}
    {left right result : Clause} {pivot : Fin vars}
    (hl : Derives vars formula bound left) (hr : Derives vars formula bound right)
    (hp : left.positive.testBit pivot.val = true)
    (hn : right.negative.testBit pivot.val = true)
    (he : resolvent left right pivot.val = result) (hw : result.width vars ≤ bound) :
    Derives vars formula bound result := by
  subst result
  exact Derives.resolve hl hr hp hn hw

def parityClause (a b c : Nat) (x y z : Bool) : Clause :=
  ⟨(if x then 0 else 2 ^ a) ||| (if y then 0 else 2 ^ b) ||| (if z then 0 else 2 ^ c),
    (if x then 2 ^ a else 0) ||| (if y then 2 ^ b else 0) ||| (if z then 2 ^ c else 0)⟩

def parityAxioms (a b c : Nat) (rhs : Bool) : List Clause :=
  [false, true].flatMap fun x =>
    [false, true].flatMap fun y =>
      [false, true].filterMap fun z =>
        if Bool.xor (Bool.xor x y) z == rhs then none else some (parityClause a b c x y z)

def incidentEdges : List Edge → Nat → Nat → List Nat
  | [], _, _ => []
  | (a, b) :: edges, v, index =>
      let rest := incidentEdges edges v (index + 1)
      if a == v || b == v then index :: rest else rest

def vertexAxioms (edges : List Edge) (charge : Nat → Bool) (v : Nat) : List Clause :=
  match incidentEdges edges v 0 with
  | [a, b, c] => parityAxioms a b c (charge v)
  | _ => []

def extensionAxioms : List Edge → Nat → List Clause
  | [], _ => []
  | (a, b) :: pairs, z => parityAxioms a b z false ++ extensionAxioms pairs (z + 1)

def tseitinWithXors (vertices : Nat) (edges pairs : List Edge)
    (charge : Nat → Bool) : List Clause :=
  (List.range vertices).flatMap (vertexAxioms edges charge) ++ extensionAxioms pairs edges.length

def undirected (a b : Nat) : Edge := (min a b, max a b)

def generalizedPetersen (n step : Nat) : List Edge :=
  (List.range n).flatMap fun i =>
    [undirected i ((i + 1) % n), undirected i (n + i),
      undirected (n + i) (n + (i + step) % n)]

end Hunt6
