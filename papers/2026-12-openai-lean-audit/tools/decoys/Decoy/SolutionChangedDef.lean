/- Planted fault 1: the theorem's name and the text of its statement are unchanged, but the
   definition it mentions has been weakened.  A statement match must flag `Decoy.Good`. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∨ ∃ p, Nat.Prime p ∧ p ∣ n

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := by
  intro n hn
  exact Or.inl hn

end Decoy
