import ComparatorChallenges.BSD

/-!
A3. What `Module.finrank ℤ E.Point` is.
-/

open Module

namespace Audit

/-- For EVERY abelian group `A` (finitely generated or not, with or without torsion):
`finrank ℤ A = dim_ℚ (ℚ ⊗_ℤ A)` (both with the junk value 0 when the rank is infinite).
This is the textbook definition of the rank of an abelian group. -/
theorem finrank_int_eq_finrank_rat_tensor (A : Type*) [AddCommGroup A] :
    Module.finrank ℤ A = Module.finrank ℚ (TensorProduct ℤ ℚ A) := by
  have hloc : IsLocalization (nonZeroDivisors ℤ) ℚ := Rat.isFractionRing
  have hmod : IsLocalizedModule (nonZeroDivisors ℤ) (TensorProduct.mk ℤ ℚ A 1) :=
    IsLocalization.tensorProduct_isLocalizedModule (nonZeroDivisors ℤ) ℚ
  have h2 := IsLocalizedModule.finrank_eq (nonZeroDivisors ℤ) (TensorProduct.mk ℤ ℚ A 1) le_rfl
  have h1 := IsLocalization.finrank_eq ℚ (N := TensorProduct ℤ ℚ A) (nonZeroDivisors ℤ) le_rfl
  exact (h1.trans h2).symm

/-- The same at the level of cardinals: no information is lost before `toNat`. -/
theorem rank_int_eq_rank_rat_tensor (A : Type) [AddCommGroup A] :
    Module.rank ℤ A = Module.rank ℚ (TensorProduct ℤ ℚ A) := by
  have hloc : IsLocalization (nonZeroDivisors ℤ) ℚ := Rat.isFractionRing
  have hmod : IsLocalizedModule (nonZeroDivisors ℤ) (TensorProduct.mk ℤ ℚ A 1) :=
    IsLocalization.tensorProduct_isLocalizedModule (nonZeroDivisors ℤ) ℚ
  have h2 := IsLocalizedModule.rank_eq (nonZeroDivisors ℤ) le_rfl (TensorProduct.mk ℤ ℚ A 1)
  have h1 := IsLocalization.rank_eq ℚ (N := TensorProduct ℤ ℚ A) (nonZeroDivisors ℤ) le_rfl
  exact (h1.trans h2).symm

/-- The instance at the Mordell-Weil group of the challenge. -/
theorem finrank_point_eq (E : WeierstrassCurve.Affine ℚ) :
    Module.finrank ℤ E.Point = Module.finrank ℚ (TensorProduct ℤ ℚ E.Point) :=
  finrank_int_eq_finrank_rat_tensor _

/-- Torsion contributes nothing: a torsion group has `finrank ℤ = 0`. -/
example : Module.finrank ℤ (ZMod 2) = 0 := by
  apply Module.finrank_eq_of_rank_eq
  rw [Nat.cast_zero, rank_eq_zero_iff]
  intro x
  refine ⟨2, by norm_num, ?_⟩
  fin_cases x <;> decide

/-- `ℚ` is not finitely generated over `ℤ` but has `finrank ℤ ℚ = 1`:
the junk value 0 is tied to INFINITE RANK, not to failure of finite generation. -/
example : Module.finrank ℤ ℚ = 1 := by
  have h : Module.finrank ℚ ℚ = Module.finrank ℤ ℚ :=
    IsLocalization.finrank_eq ℚ (nonZeroDivisors ℤ) le_rfl
  rw [← h, Module.finrank_self]

example : ¬ Module.Finite ℤ ℚ := by
  intro h
  -- a finitely generated torsion-free ℤ-module is free; ℚ is divisible, so it is not free of rank 1
  have := h
  have : Module.Free ℤ ℚ := Module.free_of_finite_type_torsion_free'
  have hr : Module.finrank ℤ ℚ = 1 := by
    have h' : Module.finrank ℚ ℚ = Module.finrank ℤ ℚ :=
      IsLocalization.finrank_eq ℚ (nonZeroDivisors ℤ) le_rfl
    rw [← h', Module.finrank_self]
  -- basis of size 1: ℚ ≃ ℤ as ℤ-modules, impossible because 2 is invertible in ℚ
  let b := Module.finBasisOfFinrankEq ℤ ℚ hr
  let e : ℚ ≃ₗ[ℤ] (Fin 1 → ℤ) := b.equivFun
  have h2 : e ((2 : ℤ) • (e.symm (fun _ => 1) / 2)) = (2 : ℤ) • e (e.symm (fun _ => 1) / 2) :=
    map_zsmul _ _ _
  have h3 : (2 : ℤ) • (e.symm (fun _ => 1) / 2) = e.symm (fun _ => 1) := by
    simp only [zsmul_eq_mul]; push_cast; ring
  rw [h3, e.apply_symm_apply] at h2
  have h4 := congrFun h2 0
  simp only [Pi.smul_apply, smul_eq_mul] at h4
  omega

/-- A free abelian group of infinite rank has the junk value `finrank ℤ = 0`. -/
example : Module.finrank ℤ (ℕ →₀ ℤ) = 0 := by
  have : Module.rank ℤ (ℕ →₀ ℤ) = Cardinal.aleph0 := by
    rw [rank_finsupp_self]; simp
  rw [Module.finrank, this]
  simp

end Audit

#print axioms Audit.finrank_int_eq_finrank_rat_tensor
#print axioms Audit.rank_int_eq_rank_rat_tensor
#print axioms Audit.finrank_point_eq
