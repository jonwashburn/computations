import OAI.NumberTheory.EllipticRank
import OAI.NumberTheory.EllipticRank.Main
import OAI.NumberTheory.RankCircuits.LT.Coda

open OAI.NumberTheory.RankCircuits

/-- The elliptic Riemann hypothesis as extracted from the solution library. -/
theorem audit_ellipticRH :
    ∀ E : WeierstrassCurve ℚ, E.IsElliptic → HW.EllipticRH E :=
  fun E hE => (OAI.NumberTheory.EllipticRank.arithmetic E hE).2.1

/-- Non-vacuity: a completion exists, and all its zeros lie on Re s = 1. -/
theorem audit_ellipticRH_nonvacuous :
    ∀ E : WeierstrassCurve ℚ, E.IsElliptic →
      ∃ L Λ : ℂ → ℂ, HW.IsCompletion E L Λ ∧ ∀ s : ℂ, Λ s = 0 → s.re = 1 := by
  intro E hE
  obtain ⟨L, Λ, h⟩ := OAI.NumberTheory.RankCircuits.LT.modularity.completion E hE
  exact ⟨L, Λ, h, audit_ellipticRH E hE L Λ h⟩

#print HW.EllipticRH
#print HW.IsCompletion
#print HW.IsLFunction
#print HW.Euler
#print Arithmetic
#print CompletionExistence
#check @OAI.NumberTheory.EllipticRank.arithmetic
#check @OAI.NumberTheory.RankCircuits.LT.modularity
#print axioms OAI.NumberTheory.EllipticRank.arithmetic
#print axioms OAI.NumberTheory.EllipticRank.upper
#print axioms audit_ellipticRH
#print axioms audit_ellipticRH_nonvacuous
