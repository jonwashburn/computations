import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L1 (ffbsd_geometry): compiled pins and junk-value checks for lines 95-326 and the
final theorem.  Every theorem ends with `#print axioms`. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry
open MonoidalCategory CartesianMonoidalCategory MonObj Filter
open scoped Topology

namespace OAI.ArithmeticGeometry.FunctionField

/-! ### 1. `Degrees`: the degree function is determined (no freedom for the prover) -/

theorem audit_degrees_unique {B : Curve} [B.Good] {P : Picard} (d d' : B.Degrees P) :
    d.degree = d'.degree := by
  funext c
  obtain ⟨L, rfl⟩ := P.surj c
  rw [d.log_normalization L 1, d'.log_normalization L 1]

#print axioms audit_degrees_unique

/-- the finsum in `log_normalization` has finite support, so it is an honest finite sum -/
theorem audit_degree_support_finite {B : Curve} [B.Good] {P : Picard} (d : B.Degrees P)
    (L : Line B.X) (a : B.X.functionFieldˣ) :
    (Function.support fun v : B.Place => Real.log v.q * (Curve.orderAt L a v : ℝ)).Finite :=
  (d.support L a).subset fun v hv => by
    simp only [Function.mem_support, ne_eq, mul_eq_zero, not_or] at hv
    exact fun h0 => hv.2 (by simp [h0])

#print axioms audit_degree_support_finite

/-! ### 2. `Completions`: the localization map is determined by `compatible` -/

theorem audit_localization_unique (B : Curve) [B.Good]
    (C : @Curve.Completions B B.canonical) (v : B.Place)
    (f : B.X.functionField →+* @Curve.Completions.Kv B B.canonical C v)
    (hf : ∀ a : v.stalk, f (algebraMap v.stalk B.X.functionField a) =
      algebraMap (@Curve.Completions.Ohat B B.canonical C v) (@Curve.Completions.Kv B B.canonical C v)
        (@Curve.Completions.completeIso B B.canonical C v (algebraMap _ _ a))) :
    f = @Curve.Completions.localization B B.canonical C v := by
  letI : B.Generic := B.canonical
  refine IsLocalization.ringHom_ext (nonZeroDivisors v.stalk) ?_
  ext a
  simp only [RingHom.comp_apply]
  rw [hf a]
  exact (Curve.Completions.compatible v a).symm

#print axioms audit_localization_unique

/-! ### 3. `NT`: the uniqueness half of `∃! h, NT d A D F h` follows from the fields of `NT` -/

theorem audit_NT_unique {B : Curve} [B.Generic] {P : Picard} (d : B.Degrees P) (A D : AV B.K)
    (L : P.Pic (A.obj ⊗ D.obj).left) (h h' : A.points →+ D.points →+ ℝ)
    (H : NT d A D L h) (H' : NT d A D L h') : h = h' := by
  obtain ⟨m⟩ := H.existence
  refine AddMonoidHom.ext fun x => AddMonoidHom.ext fun y => ?_
  have hex := fun n : ℕ => (H.sections m (lift (n • x).toMul (n • y).toMul)).exists
  choose s hs using hex
  exact tendsto_nhds_unique (H.limit m x y s hs) (H'.limit m x y s hs)

#print axioms audit_NT_unique

/-! ### 4. `Regulator`: rank zero, and what the two `BasisModTor` clauses force -/

theorem audit_regulator_rank_zero {K : Type} [Field K] (A D : AV K)
    (h : A.points →+ D.points →+ ℝ) (r : ℝ) (h0 : A.rank = 0) (hr : Regulator A D h r) :
    r = 1 := by
  obtain ⟨x, y, -, -, rfl⟩ := hr
  haveI : IsEmpty (Fin A.rank) := by rw [h0]; infer_instance
  rw [Matrix.det_isEmpty, abs_one]

#print axioms audit_regulator_rank_zero

theorem audit_basisModTor_finrank {K : Type} [Field K] (A : AV K) {n : ℕ} (x : Fin n → A.points)
    (hx : BasisModTor A x) : Module.finrank ℤ (A.points ⧸ A.tor) = n := by
  obtain ⟨b, -⟩ := hx
  simpa using Module.finrank_eq_card_basis b

#print axioms audit_basisModTor_finrank

/-- a regulator value exists only if `D(K)` modulo torsion is free of rank `A.rank` -/
theorem audit_regulator_forces_dual_rank {K : Type} [Field K] (A D : AV K)
    (h : A.points →+ D.points →+ ℝ) (r : ℝ) (hr : Regulator A D h r) :
    Module.finrank ℤ (D.points ⧸ D.tor) = A.rank ∧
      Module.finrank ℤ (A.points ⧸ A.tor) = A.rank := by
  obtain ⟨x, y, hx, hy, -⟩ := hr
  exact ⟨audit_basisModTor_finrank D y hy, audit_basisModTor_finrank A x hx⟩

#print axioms audit_regulator_forces_dual_rank

/-- the regulator value is unchanged when the pairing is negated (sign of the Poincare class) -/
theorem audit_regulator_neg {K : Type} [Field K] (A D : AV K)
    (h : A.points →+ D.points →+ ℝ) (r : ℝ) (hr : Regulator A D h r) :
    Regulator A D (-h) r := by
  obtain ⟨x, y, hx, hy, rfl⟩ := hr
  refine ⟨x, y, hx, hy, ?_⟩
  have : (Matrix.of fun i j => (-h) (x i) (y j)) = -(Matrix.of fun i j => h (x i) (y j)) := by
    ext i j; simp
  rw [this, Matrix.det_neg, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]

#print axioms audit_regulator_neg

/-! ### 5. junk cardinalities: `c ≠ 0` excludes `Nat.card = 0` for Sha, `A.tor`, `D.tor`, and `reg = 0` -/

theorem audit_formula_ne_zero {B : Curve} [B.Generic] [B.Completions] (A : AV B.K)
    (R : Restrictions A) (D : AV B.K) (reg : ℝ) (M : Neron A) (V : VolumeData M)
    (hc : ((formula A R D reg M V : ℝ) : ℂ) ≠ 0) :
    Finite (Sha A R) ∧ reg ≠ 0 ∧ Finite A.tor ∧ Finite D.tor ∧
      (∏ᶠ v : B.Place, (M.c v : ℝ)) ≠ 0 := by
  have hc' : formula A R D reg M V ≠ 0 := by exact_mod_cast hc
  unfold formula at hc'
  have h3 := right_ne_zero_of_mul hc'
  have h12 := left_ne_zero_of_mul hc'
  have h1 := left_ne_zero_of_mul h12
  rw [div_ne_zero_iff] at h1
  obtain ⟨hnum, hden⟩ := h1
  have hS : (Nat.card (Sha A R) : ℝ) ≠ 0 := left_ne_zero_of_mul hnum
  have hreg : reg ≠ 0 := right_ne_zero_of_mul hnum
  have hA : (Nat.card A.tor : ℝ) ≠ 0 := left_ne_zero_of_mul hden
  have hD : (Nat.card D.tor : ℝ) ≠ 0 := right_ne_zero_of_mul hden
  refine ⟨?_, hreg, ?_, ?_, h3⟩
  · exact Nat.finite_of_card_ne_zero (by exact_mod_cast hS)
  · exact Nat.finite_of_card_ne_zero (by exact_mod_cast hA)
  · exact Nat.finite_of_card_ne_zero (by exact_mod_cast hD)

#print axioms audit_formula_ne_zero

/-! ### 6. the zero abelian variety is in scope (the type `AV K` is inhabited) -/

def auditTrivialAV (K : Type) [Field K] : AV K where
  obj := 𝟙_ (Over (Spec (.of K)))
  proper := by
    show IsProper (𝟙_ (Over (Spec (.of K)))).hom
    change IsProper (𝟙 (Spec (.of K)))
    infer_instance
  geom := by
    change GeometricallyIntegral (𝟙 (Spec (.of K)))
    refine ⟨fun L _ y Z fst snd hpb => ?_⟩
    have : IsIso snd := hpb.isIso_snd_of_isIso
    exact isIntegral_of_isOpenImmersion snd

#print axioms auditTrivialAV

end OAI.ArithmeticGeometry.FunctionField
