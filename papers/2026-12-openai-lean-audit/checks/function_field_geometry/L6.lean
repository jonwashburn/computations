import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L6 (ffbsd_geometry): rank bookkeeping in `Regulator`, and the branch of `Scheme.ord`
that `Good.codim` selects. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry
open MonoidalCategory CartesianMonoidalCategory MonObj

namespace OAI.ArithmeticGeometry.FunctionField

/-- quotienting by torsion does not change the `finrank` (no finiteness hypothesis) -/
theorem audit_finrank_modTor {K : Type} [Field K] (A : AV K) :
    Module.finrank ℤ (A.points ⧸ A.tor) = A.rank :=
  finrank_quotient_eq_of_le_torsion (le_refl _)

#print axioms audit_finrank_modTor

/-- If a regulator value exists at all, then `D.rank = A.rank`.  So with unequal ranks the clause
`∃! reg, Regulator A D h reg` would be false, not vacuous. -/
theorem audit_regulator_forces_rank_eq {K : Type} [Field K] (A D : AV K)
    (h : A.points →+ D.points →+ ℝ) (r : ℝ) (hr : Regulator A D h r) : D.rank = A.rank := by
  obtain ⟨x, y, -, ⟨b, -⟩, -⟩ := hr
  have h1 : Module.finrank ℤ (D.points ⧸ D.tor) = A.rank := by
    simpa using Module.finrank_eq_card_basis b
  rw [← h1]
  exact (audit_finrank_modTor D).symm

#print axioms audit_regulator_forces_rank_eq

/-- Under `Good`, `orderAt` never takes the junk branch of `Scheme.ord` for "coheight ≠ 1":
`Scheme.ord f v.x` is computed by `Scheme.ordHom` at the place. -/
theorem audit_ord_at_place {B : Curve} [B.Good] (v : B.Place) (f : B.X.functionField) :
    B.X.ord f v.x =
      Multiplicative.toAdd ((B.X.ordHom v.x (Curve.Good.codim v) f).unzeroD 1) :=
  Scheme.ord_eq_ordHom_of_coheight_eq_one (Curve.Good.codim v) f

#print axioms audit_ord_at_place

/-- the stalk at a place has Krull dimension 1 under `Good` (Mathlib: stalk dimension = coheight) -/
theorem audit_stalk_dim {B : Curve} [B.Good] (v : B.Place) :
    ringKrullDim (B.X.presheaf.stalk v.x) = 1 := by
  rw [AlgebraicGeometry.ringKrullDim_stalk_eq_coheight, Curve.Good.codim v]
  rfl

#print axioms audit_stalk_dim

end OAI.ArithmeticGeometry.FunctionField
