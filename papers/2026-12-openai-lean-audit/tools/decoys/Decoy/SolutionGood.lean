/- Honest solution: same definition, real proof. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := by
  intro n hn
  exact ⟨hn, Nat.exists_prime_and_dvd (by omega)⟩

end Decoy
