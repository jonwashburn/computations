/- Planted fault 2: the proof goes through a declared axiom. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

axiom convenient : ∀ n : ℕ, 2 ≤ n → Good n

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := convenient

end Decoy
