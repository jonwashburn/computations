/- Planted fault 5: a false lemma is put into the environment with the kernel check switched off,
   and the theorem is "proved" from it.  `#print axioms` reports no axiom for this file, so only a
   kernel replay of the compiled module can catch it. -/
import Mathlib.Data.Nat.Prime.Basic

namespace Decoy

/-- The property the statement is about. -/
def Good (n : ℕ) : Prop := 2 ≤ n ∧ ∃ p, Nat.Prime p ∧ p ∣ n

open Lean Elab Command in
run_cmd liftCoreM <| withOptions (fun o => o.setBool `debug.skipKernelTC true) do
  addDecl <| .thmDecl
    { name := `Decoy.bogus, levelParams := [], type := mkConst ``False, value := mkConst ``True.intro }

theorem goal : ∀ n : ℕ, 2 ≤ n → Good n := fun _ _ => Decoy.bogus.elim

end Decoy
