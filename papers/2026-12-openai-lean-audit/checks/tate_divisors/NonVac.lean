import ComparatorChallenges.TateDivisorsSurface

/-!
Audit part tate_surface, file NonVac: the hypotheses of the challenge statement are satisfiable
by a non-empty scheme (`Projective` is not vacuous).
-/

attribute [-instance] CategoryTheory.catToReflQuiver

open CategoryTheory Limits Opposite AlgebraicGeometry
open OAI.ArithmeticGeometry.FunctionField

namespace Audit

attribute [local instance] MvPolynomial.gradedAlgebra

/-- The identity of any scheme is `Projective` in the file's sense (one variable: `P^0`). -/
theorem projective_id (Y : Scheme.{0}) :
    OAI.ArithmeticGeometry.FunctionField.Projective (𝟙 Y) := by
  let φ : MvPolynomial PUnit.{1} ℤ →+* Γ(Y, ⊤) :=
    MvPolynomial.eval₂Hom (Int.castRingHom Γ(Y, ⊤)) (fun _ => 1)
  have hx : (MvPolynomial.X PUnit.unit : MvPolynomial PUnit.{1} ℤ) ∈
      (HomogeneousIdeal.irrelevant (MvPolynomial.homogeneousSubmodule PUnit.{1} ℤ)).toIdeal :=
    HomogeneousIdeal.mem_irrelevant_of_mem _ Nat.one_pos (MvPolynomial.isHomogeneous_X ℤ PUnit.unit)
  have hf : (HomogeneousIdeal.irrelevant
      (MvPolynomial.homogeneousSubmodule PUnit.{1} ℤ)).toIdeal.map φ = ⊤ := by
    rw [Ideal.eq_top_iff_one]
    have h1 := Ideal.mem_map_of_mem φ hx
    simpa [φ] using h1
  let g : Y ⟶ Proj (MvPolynomial.homogeneousSubmodule PUnit.{1} ℤ) :=
    Proj.fromOfGlobalSections _ φ hf
  refine ⟨PUnit.{1}, inferInstance, g, ?_⟩
  haveI : IsClosedImmersion (prod.lift (𝟙 Y) g ≫ prod.fst) := by
    rw [prod.lift_fst]; infer_instance
  haveI : IsSeparated (prod.fst : Y ⨯ Proj (MvPolynomial.homogeneousSubmodule PUnit.{1} ℤ) ⟶ Y) :=
    MorphismProperty.of_isPullback (P := @IsSeparated)
      (IsPullback.of_hasBinaryProduct' (X := Y)
        (Y := Proj (MvPolynomial.homogeneousSubmodule PUnit.{1} ℤ))).flip inferInstance
  exact IsClosedImmersion.of_comp (prod.lift (𝟙 Y) g) prod.fst

/-- All hypotheses of the challenge statement hold for the non-empty scheme `Spec k`. -/
theorem hypotheses_satisfiable (k : Type) [Field k] [Finite k] :
    ∃ (X : Scheme.{0}) (f : X ⟶ Spec (.of k)) (_ : Smooth f),
      OAI.ArithmeticGeometry.FunctionField.Projective f ∧ Order.krullDim X ≤ 2 ∧ Nonempty X := by
  refine ⟨Spec (.of k), 𝟙 _, inferInstance, projective_id _, ?_, ?_⟩
  · haveI : Subsingleton (Spec (CommRingCat.of k)) :=
      inferInstanceAs (Subsingleton (PrimeSpectrum k))
    exact (Order.krullDim_nonpos_of_subsingleton).trans (by norm_num)
  · exact inferInstanceAs (Nonempty (PrimeSpectrum k))

end Audit

#print axioms Audit.projective_id
#print axioms Audit.hypotheses_satisfiable
