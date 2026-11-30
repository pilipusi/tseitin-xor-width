import Resolution

namespace Hunt6

inductive ClauseTree where
  | empty
  | node (clause : Clause) (left right : ClauseTree)

def ClauseTree.entries : ClauseTree → List Clause
  | .empty => []
  | .node c left right => c :: (left.entries ++ right.entries)

def Clause.before (a b : Clause) : Prop :=
  a.positive < b.positive ∨ (a.positive = b.positive ∧ a.negative < b.negative)

instance (a b : Clause) : Decidable (a.before b) := by
  unfold Clause.before
  infer_instance

def ClauseTree.contains (c : Clause) : ClauseTree → Bool
  | .empty => false
  | .node d left right =>
      if c = d then true else if c.before d then left.contains c else right.contains c

theorem ClauseTree.contains_sound {family : ClauseTree} {c : Clause}
    (check : family.contains c = true) : c ∈ family.entries := by
  induction family with
  | empty => simp [contains] at check
  | node d left right ihl ihr =>
      by_cases same : c = d
      · simp [entries, same]
      · by_cases earlier : c.before d
        · have h : left.contains c = true := by simpa [contains, same, earlier] using check
          exact List.mem_cons_of_mem _ (List.mem_append_left _ (ihl h))
        · have h : right.contains c = true := by simpa [contains, same, earlier] using check
          exact List.mem_cons_of_mem _ (List.mem_append_right _ (ihr h))

/-- Check every ordered parent pair with the pivot in the required signs. -/
def closedAt (vars bound : Nat) (family : ClauseTree) (pivot : Nat) : Bool :=
  let positive := family.entries.filter (fun c => c.positive.testBit pivot)
  let negative := family.entries.filter (fun c => c.negative.testBit pivot)
  positive.all fun left => negative.all fun right =>
    let result := resolvent left right pivot
    family.contains result || decide (bound < result.width vars)

theorem resolvent_mem_of_checked {vars bound pivot : Nat} {family : ClauseTree}
    {left right : Clause} (check : closedAt vars bound family pivot = true)
    (hl : left ∈ family.entries) (hr : right ∈ family.entries)
    (hp : left.positive.testBit pivot = true) (hn : right.negative.testBit pivot = true)
    (hw : (resolvent left right pivot).width vars ≤ bound) :
    resolvent left right pivot ∈ family.entries := by
  unfold closedAt at check
  have hleft := List.all_eq_true.mp check left (List.mem_filter.mpr ⟨hl, hp⟩)
  have hright := List.all_eq_true.mp hleft right (List.mem_filter.mpr ⟨hr, hn⟩)
  have hmember : family.contains (resolvent left right pivot) = true := by
    simpa [Nat.not_lt_of_ge hw] using hright
  exact ClauseTree.contains_sound hmember

theorem Derives.mem_of_closed {vars bound : Nat} {formula : List Clause} {family : ClauseTree}
    (seeds : formula.all family.contains = true)
    (checked : (List.range vars).all (closedAt vars bound family) = true)
    {result : Clause} (d : Derives vars formula bound result) : result ∈ family.entries := by
  induction d with
  | initial h _ _ _ => exact ClauseTree.contains_sound (List.all_eq_true.mp seeds _ h)
  | @resolve left right pivot _ _ hp hn hw ihl ihr =>
      have h := List.all_eq_true.mp checked pivot.val (List.mem_range.mpr pivot.isLt)
      exact resolvent_mem_of_checked h ihl ihr hp hn hw

end Hunt6
