import Std

namespace TimeWarp

/-- Order comparisons with the two distinct infinite labels. -/
inductive Label where
  | finite (value : Nat)
  | lambda
  | omega

def le : Label → Label → Prop
  | .finite n, .finite m => n ≤ m
  | .lambda, .finite _ | .omega, .finite _ | .omega, .lambda => False
  | _, _ => True

theorem le_refl (a : Label) : le a a := by
  cases a <;> simp [le]

theorem le_trans {a b c : Label} (hab : le a b) (hbc : le b c) :
    le a c := by
  cases a <;> cases b <;> cases c <;> simp_all [le] <;> omega

theorem le_total (a b : Label) : le a b ∨ le b a := by
  cases a <;> cases b <;> simp [le] <;> omega

def Monotone (f : Label → Label) : Prop :=
  ∀ ⦃a b⦄, le a b → le (f a) (f b)

theorem high_composition (f g : Label → Label) (hf : Monotone f)
    (a b : Label) :
    le b (f (g a)) ↔ ∃ z, le z (g a) ∧ le b (f z) := by
  constructor
  · intro h
    exact ⟨g a, le_refl _, h⟩
  · rintro ⟨z, hz, hb⟩
    exact le_trans hb (hf hz)

theorem low_composition (f g : Label → Label) (hf : Monotone f)
    (a b : Label) :
    ¬ le b (f (g a)) ↔ ∃ z, le (g a) z ∧ ¬ le b (f z) := by
  constructor
  · intro h
    exact ⟨g a, le_refl _, h⟩
  · rintro ⟨z, hz, hb⟩ ha
    exact hb (le_trans ha (hf hz))

theorem finite_upper_bound (x : Label) (z : Nat) :
    le x (.finite z) ↔ ¬ le (.finite (z + 1)) x := by
  cases x <;> simp [le] <;> omega

theorem lambda_upper_bound (x : Label) :
    le x .lambda ↔ ¬ le .omega x := by
  cases x <;> simp [le]

/-- Once r is a first positive finite crossing, its predecessor supplies
    exactly the finite positive thresholds of the involution output. -/
theorem first_crossing_threshold (f : Nat → Label) (a : Label)
    (r b : Nat) (hr : 0 < r)
    (mono : ∀ ⦃i j⦄, i ≤ j → le (f i) (f j))
    (before : ∀ n < r, ¬ le a (f n)) (crosses : le a (f r)) :
    b ≤ r - 1 ↔ ¬ le a (f b) := by
  constructor
  · intro hb
    exact before b (by omega)
  · intro hb
    by_cases hbr : b < r
    · omega
    · exact False.elim (hb (le_trans crosses (mono (by omega))))

/-- Compress consecutive recorded values by counting smaller distinct labels. -/
theorem rank_successor (labels : List Nat) (distinct : labels.Nodup)
    (x : Nat) (hx : x ∈ labels) :
    (labels.filter (· < x + 1)).length = (labels.filter (· < x)).length + 1 := by
  induction labels with
  | nil => simp at hx
  | cons head tail ih =>
    rw [List.nodup_cons] at distinct
    simp only [List.mem_cons] at hx
    rcases hx with h | h
    · subst head
      have same : tail.filter (· < x + 1) = tail.filter (· < x) := by
        apply List.filter_congr
        intro y hy
        have hn : y ≠ x := by
          intro he
          subst y
          exact distinct.1 hy
        have eq : y < x + 1 ↔ y < x := by omega
        simp [eq]
      simp [same]
    · have hn : head ≠ x := by
        intro he
        subst head
        exact distinct.1 h
      have eq : head < x + 1 ↔ head < x := by omega
      simp only [List.filter_cons, eq]
      split <;> simp [ih distinct.2 h]

#print axioms high_composition
#print axioms low_composition
#print axioms finite_upper_bound
#print axioms lambda_upper_bound
#print axioms first_crossing_threshold
#print axioms rank_successor

end TimeWarp
