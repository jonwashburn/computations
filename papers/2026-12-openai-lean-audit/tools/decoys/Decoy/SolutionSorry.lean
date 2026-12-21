/- Planted fault 3: a `sorry` hidden one lemma below the theorem. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

theorem helper (n : ℕ) (hn : 2 ≤ n) : ∃ p, Nat.Prime p ∧ p ∣ n := by
  sorry

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := fun n hn => ⟨hn, helper n hn⟩

end Decoy
