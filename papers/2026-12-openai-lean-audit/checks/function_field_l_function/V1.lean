import ComparatorChallenges.FunctionFieldBSD
open OAI.ArithmeticGeometry.FunctionField
open CategoryTheory Limits Opposite AlgebraicGeometry
open scoped OAI.ArithmeticGeometry.FunctionField.Curve.Place

/-!
Audit part ffbsd_lfunction: machine-checked pinning facts about the second half of
ComparatorChallenges/FunctionFieldBSD.lean.  Nothing here proves or refutes the challenge theorem;
each lemma records one reason why a degenerate choice or a junk value is not available.
-/

noncomputable section
namespace Audit386

/-! ## A. the constant field has at least two elements -/

theorem B_q_two_le (B : Curve) : 2 ≤ B.q := by
  unfold Curve.q
  have : Fintype B.k := Fintype.ofFinite B.k
  rw [Nat.card_eq_fintype_card]
  exact Fintype.one_lt_card

/-! ## B. `Adic`: `HZ` with `proj` is a limit cone; `pullZ` and the `ℤ_[ℓ]`-action are determined -/

section AdicPin
variable {ℓ : ℕ} [Fact ℓ.Prime] {i : ℕ} (h : Adic ℓ i)

theorem proj_jointly_injective {X : Scheme.{0}} (x y : h.HZ X)
    (hxy : ∀ n, h.proj n x = h.proj n y) : x = y := by
  obtain ⟨z, _, hz⟩ := h.limit (fun n => h.proj n y) (fun n => h.compat y n)
  exact (hz x hxy).trans (hz y (fun _ => rfl)).symm

theorem pullZ_determined {X Y : Scheme.{0}} (f : X ⟶ Y) (g : h.HZ Y → h.HZ X)
    (hg : ∀ x n, h.proj n (g x) = (h.invImage f).pull (h.coeff f n) i (h.proj n x)) :
    g = h.pullZ f := by
  funext x
  apply proj_jointly_injective h
  intro n
  rw [hg, h.pullZ_proj]

theorem smul_determined {X : Scheme.{0}} (a : ℤ_[ℓ]) (x y : h.HZ X)
    (hy : ∀ n, h.proj n y = (a.toZModPow n).val • h.proj n x) : y = a • x := by
  apply proj_jointly_injective h
  intro n
  rw [hy, h.smul]

end AdicPin

/-! ## C. `VolumeData`: the cohomology groups are finite and `χ` is determined by the Lie sheaf -/

section Vol
variable {B : Curve} [B.Generic] {A : AV B.K} {M : Neron A}

theorem volume_H_card_ne_zero (V : VolumeData M) (i : ℕ) : Nat.card (HZar V.lie.sheaf i) ≠ 0 := by
  rw [V.card i]
  exact pow_ne_zero _ (by have := B_q_two_le B; omega)

theorem volume_H_finite (V : VolumeData M) (i : ℕ) : Finite (HZar V.lie.sheaf i) :=
  Nat.finite_of_card_ne_zero (volume_H_card_ne_zero V i)

theorem volume_dim_determined (V V' : VolumeData M) (hl : V.lie = V'.lie) (i : ℕ) :
    V.dim i = V'.dim i := by
  have h1 := V.card i
  have h2 := V'.card i
  rw [hl] at h1
  exact Nat.pow_right_injective (B_q_two_le B) (h1.symm.trans h2)

theorem volume_chi_determined (V V' : VolumeData M) (hl : V.lie = V'.lie) : V.χ = V'.χ := by
  simp only [VolumeData.χ, volume_dim_determined V V' hl]

/-- Stronger: an isomorphism of the two Lie sheaves is enough. -/
theorem volume_chi_of_iso (V V' : VolumeData M) (e : V.lie.sheaf ≅ V'.lie.sheaf) : V.χ = V'.χ := by
  have key : ∀ i, V.dim i = V'.dim i := by
    intro i
    have h1 := V.card i
    have h2 := V'.card i
    have hc : Nat.card (HZar V.lie.sheaf i) = Nat.card (HZar V'.lie.sheaf i) :=
      Nat.card_congr (((Abelian.extFunctorObj _ i).mapIso e).addCommGroupIsoToAddEquiv).toEquiv
    exact Nat.pow_right_injective (B_q_two_le B) (h1.symm.trans (hc.trans h2))
  simp only [VolumeData.χ, key]

theorem prod_c_genuine (V : VolumeData M) :
    ∏ᶠ v : B.Place, (M.c v : ℝ) = ∏ v ∈ V.support.toFinset, (M.c v : ℝ) := by
  apply finprod_eq_prod_of_mulSupport_subset
  intro v hv
  rw [Function.mem_mulSupport] at hv
  simp only [Set.Finite.coe_toFinset, Set.mem_ofPred_eq]
  intro h1
  exact hv (by rw [h1]; simp)

theorem prod_c_pos (V : VolumeData M) : 0 < ∏ᶠ v : B.Place, (M.c v : ℝ) := by
  rw [prod_c_genuine V]
  apply Finset.prod_pos
  intro v _
  exact_mod_cast Nat.pos_of_ne_zero (V.components v)

end Vol

/-! ## D. `formula`: a nonzero value rules out every junk factor -/

section Formula
variable {B : Curve} [B.Generic] [B.Completions] (A : AV B.K) (R : Restrictions A) (D : AV B.K)
  (reg : ℝ) (M : Neron A) (V : VolumeData M)

theorem formula_ne_zero_factors (hf : formula A R D reg M V ≠ 0) :
    Nat.card (Sha A R) ≠ 0 ∧ reg ≠ 0 ∧ Nat.card A.tor ≠ 0 ∧ Nat.card D.tor ≠ 0 := by
  unfold formula at hf
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h0; apply hf; rw [h0]; simp
  · intro h0; apply hf; rw [h0]; simp
  · intro h0; apply hf; rw [h0]; simp
  · intro h0; apply hf; rw [h0]; simp

theorem dual_tor_finite_of_formula_ne_zero (hf : formula A R D reg M V ≠ 0) : Finite D.tor :=
  Nat.finite_of_card_ne_zero (formula_ne_zero_factors A R D reg M V hf).2.2.2

theorem sha_finite_of_formula_ne_zero (hf : formula A R D reg M V ≠ 0) : Finite (Sha A R) :=
  Nat.finite_of_card_ne_zero (formula_ne_zero_factors A R D reg M V hf).1

theorem formula_cast_ne_zero_iff :
    ((formula A R D reg M V : ℝ) : ℂ) ≠ 0 ↔ formula A R D reg M V ≠ 0 := by
  simp

/-- The limit in the last clause determines the constant. -/
theorem limit_unique (f : ℂ → ℂ) (n : ℕ) (c c' : ℂ)
    (h : Filter.Tendsto (fun s => f s / (s - 1) ^ n) (nhdsWithin 1 {1}ᶜ) (nhds c))
    (h' : Filter.Tendsto (fun s => f s / (s - 1) ^ n) (nhdsWithin 1 {1}ᶜ) (nhds c')) : c = c' :=
  tendsto_nhds_unique h h'

end Formula

/-! ## E. `Continuation`: the quotient `num / den` is unique as a rational function -/

theorem atShift_sub_mul (q : ℕ) (a b c d : Polynomial ℚ) (s : ℂ) :
    atShift q (a * b - c * d) s = atShift q a s * atShift q b s - atShift q c s * atShift q d s := by
  simp [atShift]

theorem continuation_unique {B : Curve} (pol : B.Place → Polynomial ℚ)
    (num den num' den' : Polynomial ℚ)
    (h : Continuation pol num den) (h' : Continuation pol num' den') :
    num * den' = num' * den := by
  obtain ⟨_, c, hc⟩ := h
  obtain ⟨_, c', hc'⟩ := h'
  have hq : (1 : ℝ) < (B.q : ℝ) := by exact_mod_cast (B_q_two_le B)
  have hlog : 0 < Real.log (B.q : ℝ) := Real.log_pos hq
  have hvan : ∀ s : ℂ, max c c' < s.re → atShift B.q (num * den' - num' * den) s = 0 := by
    intro s hs
    obtain ⟨_, hd, _, hp⟩ := hc s (lt_of_le_of_lt (le_max_left _ _) hs)
    obtain ⟨_, hd', _, hp'⟩ := hc' s (lt_of_le_of_lt (le_max_right _ _) hs)
    have heq := hp.unique hp'
    unfold L at heq
    rw [div_eq_div_iff hd hd'] at heq
    rw [atShift_sub_mul, heq, sub_self]
  let pt : ℕ → ℂ := fun n =>
    Complex.exp ((1 - (((max c c' + 1 + (n : ℝ) : ℝ)) : ℂ)) * ((Real.log (B.q : ℝ) : ℝ) : ℂ))
  have hroot : ∀ n : ℕ, pt n ∈ {x | ((num * den' - num' * den).map (algebraMap ℚ ℂ)).IsRoot x} := by
    intro n
    have hre : max c c' < ((((max c c' + 1 + (n : ℝ) : ℝ)) : ℂ)).re := by
      rw [Complex.ofReal_re]
      have : (0 : ℝ) ≤ (n : ℝ) := Nat.cast_nonneg n
      linarith
    exact hvan _ hre
  have hinj : Function.Injective pt := by
    intro m n hmn
    have h3 := congrArg (fun z : ℂ => ‖z‖) hmn
    simp only [pt, Complex.norm_exp, Complex.re_mul_ofReal, Complex.sub_re, Complex.one_re,
      Complex.ofReal_re] at h3
    have h4 := Real.exp_injective h3
    have h5 := mul_right_cancel₀ hlog.ne' h4
    have h6 : (m : ℝ) = (n : ℝ) := by linarith
    exact_mod_cast h6
  have hzero : (num * den' - num' * den).map (algebraMap ℚ ℂ) = 0 :=
    Polynomial.eq_zero_of_infinite_isRoot _ (Set.infinite_of_injective_forall_mem hinj hroot)
  have hD : num * den' - num' * den = 0 := by
    apply Polynomial.map_injective _ (algebraMap ℚ ℂ).injective
    rw [hzero, Polynomial.map_zero]
  exact sub_eq_zero.mp hD

/-- `num = 0` is impossible, and the half-plane is never empty. -/
theorem continuation_num_ne_zero {B : Curve} (pol : B.Place → Polynomial ℚ) (num den : Polynomial ℚ)
    (h : Continuation pol num den) : num ≠ 0 := by
  obtain ⟨_, c, hc⟩ := h
  rintro rfl
  obtain ⟨_, _, hL, _⟩ := hc ((c + 1 : ℝ) : ℂ) (by rw [Complex.ofReal_re]; linarith)
  exact hL (by simp [L, atShift])

/-! ## F. `LocalPolynomial`: uniqueness and normalisation -/

section LP
variable {ℓ : ℕ} [Fact ℓ.Prime] {B : Curve} [B.Generic] [B.Completions] (v : B.Place)
  (A : AV B.K) (T : AdicOne ℓ)

theorem localPolynomial_unique (P P' : Polynomial ℚ)
    (hP : v.LocalPolynomial A T P) (hP' : v.LocalPolynomial A T P') (hσ : ∃ σ, v.Geometric σ) :
    P = P' := by
  obtain ⟨σ, hσ⟩ := hσ
  obtain ⟨hs, h1⟩ := hP.determinant σ hσ
  obtain ⟨hs', h2⟩ := hP'.determinant σ hσ
  have : Infinite ℚ_[ℓ] := Infinite.of_injective (fun n : ℕ => (n : ℚ_[ℓ])) Nat.cast_injective
  have hmap : P.map (algebraMap ℚ ℚ_[ℓ]) = P'.map (algebraMap ℚ ℚ_[ℓ]) :=
    Polynomial.funext (fun t => (h1 t).trans (h2 t).symm)
  exact Polynomial.map_injective _ (algebraMap ℚ ℚ_[ℓ]).injective hmap

/-- Constant term one: the polynomial is an inverse Euler factor. -/
theorem localPolynomial_eval_zero (P : Polynomial ℚ)
    (hP : v.LocalPolynomial A T P) (hσ : ∃ σ, v.Geometric σ) : P.eval 0 = 1 := by
  obtain ⟨σ, hσ⟩ := hσ
  obtain ⟨hs, h1⟩ := hP.determinant σ hσ
  have h0 := h1 0
  have hdet : LinearMap.det
      (1 - ((0 : ℚ_[ℓ]) / (v.q : ℚ_[ℓ])) • LinearMap.restrict (v.act A T σ) hs) = 1 := by
    rw [zero_div, zero_smul]
    first
      | simp
      | (rw [sub_zero]; exact map_one _)
      | (have e : (1 : Module.End ℚ_[ℓ] ↥(v.invSpace A T)) - 0 = 1 := by
           ext x; simp
         rw [e]; exact map_one _)
      | (have e : (1 : Module.End ℚ_[ℓ] ↥(v.invSpace A T)) - 0 = 1 := sub_zero _
         erw [e]; exact map_one _)
  rw [hdet, Polynomial.eval_zero_map] at h0
  exact (algebraMap ℚ ℚ_[ℓ]).injective (by rw [h0, map_one])

end LP

theorem localPolynomials_unique {B : Curve} [B.Generic] [B.Completions] (T : AllPrimes) (A : AV B.K)
    (pol pol' : B.Place → Polynomial ℚ) (hS : ∀ v : B.Place, v.Setup)
    (ℓ0 : ℕ) [Fact ℓ0.Prime] (hℓ : (ℓ0 : B.K) ≠ 0)
    (h : LocalPolynomials T A pol) (h' : LocalPolynomials T A pol') : pol = pol' :=
  funext fun v => localPolynomial_unique v A (T ℓ0) _ _ (h v ℓ0 hℓ) (h' v ℓ0 hℓ) (hS v).frobenius

/-! ## G. `ResidueAction` and the direction of `onBar` -/

section Res
variable {B : Curve} [B.Generic] [B.Completions] (v : B.Place)

theorem residueAction_iff_mem_maximalIdeal [IsLocalRing v.integers] (m : ℕ) (σ : v.G) :
    v.ResidueAction m σ ↔ ∀ x : v.integers, ∃ y : v.integers, y.val = σ x.val ∧
      y ^ m - x ∈ IsLocalRing.maximalIdeal v.integers := by
  simp only [Curve.Place.ResidueAction, IsLocalRing.mem_maximalIdeal, mem_nonunits_iff]

theorem inertia_iff_mem_maximalIdeal [IsLocalRing v.integers] (σ : v.G) :
    v.Inertia σ ↔ ∀ x : v.integers, ∃ y : v.integers, y.val = σ x.val ∧
      y - x ∈ IsLocalRing.maximalIdeal v.integers := by
  simp only [Curve.Place.Inertia, Curve.Place.ResidueAction, IsLocalRing.mem_maximalIdeal,
    mem_nonunits_iff, pow_one]

/-- `onBar σ` is the restriction of `σ` itself (not of its inverse). -/
theorem onBar_coe (σ : v.G) (x : v.bar) :
    ((v.onBar σ x : v.bar) : v.closure) = σ (x : v.closure) := rfl

end Res

end Audit386

#print axioms Audit386.B_q_two_le
#print axioms Audit386.proj_jointly_injective
#print axioms Audit386.pullZ_determined
#print axioms Audit386.smul_determined
#print axioms Audit386.volume_H_finite
#print axioms Audit386.volume_chi_determined
#print axioms Audit386.volume_chi_of_iso
#print axioms Audit386.prod_c_genuine
#print axioms Audit386.prod_c_pos
#print axioms Audit386.formula_ne_zero_factors
#print axioms Audit386.dual_tor_finite_of_formula_ne_zero
#print axioms Audit386.formula_cast_ne_zero_iff
#print axioms Audit386.limit_unique
#print axioms Audit386.continuation_unique
#print axioms Audit386.continuation_num_ne_zero
#print axioms Audit386.localPolynomial_unique
#print axioms Audit386.localPolynomial_eval_zero
#print axioms Audit386.localPolynomials_unique
#print axioms Audit386.residueAction_iff_mem_maximalIdeal
#print axioms Audit386.inertia_iff_mem_maximalIdeal
#print axioms Audit386.onBar_coe
#print axioms Audit386.volume_H_card_ne_zero
#print axioms Audit386.volume_dim_determined
#print axioms Audit386.sha_finite_of_formula_ne_zero
#print axioms Audit386.atShift_sub_mul
