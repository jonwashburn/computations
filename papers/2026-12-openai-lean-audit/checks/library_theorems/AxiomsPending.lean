-- Run after the solution modules were compiled; the output is in AxiomsPending.log.
-- Do not import ComparatorChallenges.BSD here: its names clash with OAI.NumberTheory.BSD.WeakBSD.
import OAI.NumberTheory.BSD.WeakBSD
import OAI.NumberTheory.BSD.RADCOM
import OAI.NumberTheory.EllipticRank
import OAI.NumberTheory.ShaAV
import OAI.NumberTheory.RankCircuits.LT.Coda
import OAI.NumberTheory.RankCircuits.XL.Modularity

open OAI.NumberTheory

#print axioms WeierstrassCurve.Affine.Rat.weakBSD
#print axioms BSD.RADCOM.main
#print axioms BSD.RADCOM.independent
#print axioms EllipticRank.upper
#print axioms EllipticRank.arithmetic
#print axioms RankCircuits.LT.modularity
#print axioms SAV.cor10

/-- Elliptic RH extracted as a standalone statement from the library's `Arithmetic`. -/
theorem audit_elliptic_rh :
    ∀ E : WeierstrassCurve ℚ, E.IsElliptic → RankCircuits.HW.EllipticRH E :=
  fun E hE => (EllipticRank.arithmetic E hE).2.1
#print axioms audit_elliptic_rh

/-- Non-vacuity: a completion exists for every elliptic curve over ℚ. -/
theorem audit_completion_exists : RankCircuits.CompletionExistence :=
  RankCircuits.XL.Modularity.completion RankCircuits.LT.modularity
#print axioms audit_completion_exists
