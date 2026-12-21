/- Positive control: a miniature comparator challenge.  The statement uses one custom definition. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := by
  sorry

end Decoy
