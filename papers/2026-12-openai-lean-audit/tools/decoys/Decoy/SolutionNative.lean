/- Planted fault 4: a step delegated to compiled code with `native_decide`. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

theorem small : (10 : ℕ) ^ 3 < 2 ^ 10 := by native_decide

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := by
  intro n hn
  have _ := small
  exact ⟨hn, Nat.exists_prime_and_dvd (by omega)⟩

end Decoy
