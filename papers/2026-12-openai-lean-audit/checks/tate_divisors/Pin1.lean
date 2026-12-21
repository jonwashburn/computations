import ComparatorChallenges.TateDivisorsSurface

/-!
Audit part tate_surface, file Pin1: compiled statements that the data a prover may choose in
`Picard`, `Adic` and `Kummer` are determined by the stated fields.
-/

attribute [-instance] CategoryTheory.catToReflQuiver

open CategoryTheory Limits Opposite AlgebraicGeometry
open OAI.ArithmeticGeometry.FunctionField

namespace Audit

/-! ### Picard -/

theorem line_ext {X : Scheme.{0}} : ∀ (L M : Line X), L.toAtlas = M.toAtlas → L = M
  | ⟨a, _⟩, ⟨b, _⟩, h => by
    have hab : a = b := h
    subst hab
    rfl

theorem picard_cl_eq_iff (P P' : Picard) {X : Scheme.{0}} (L M : Line X) :
    P.cl L = P.cl M ↔ P'.cl L = P'.cl M := by
  rw [P.iso, P'.iso]

noncomputable def picardMap (P P' : Picard) (X : Scheme.{0}) : P.Pic X → P'.Pic X :=
  fun a => P'.cl (Classical.choose (P.surj a))

theorem picardMap_cl (P P' : Picard) {X : Scheme.{0}} (L : Line X) :
    picardMap P P' X (P.cl L) = P'.cl L :=
  (picard_cl_eq_iff P P' _ _).mp (Classical.choose_spec (P.surj (P.cl L)))

theorem picardMap_sub (P P' : Picard) {X : Scheme.{0}} (a b : P.Pic X) :
    picardMap P P' X (a - b) = picardMap P P' X a - picardMap P P' X b := by
  obtain ⟨L, rfl⟩ := P.surj a
  obtain ⟨M, rfl⟩ := P.surj b
  obtain ⟨N, hN, hNcl⟩ := P.sub L M
  obtain ⟨N', hN', hNcl'⟩ := P'.sub L M
  have hNN : N = N' := line_ext N N' (hN.trans hN'.symm)
  subst hNN
  rw [← hNcl, picardMap_cl, picardMap_cl, picardMap_cl, hNcl']

theorem picardMap_inv (P P' : Picard) {X : Scheme.{0}} (a : P.Pic X) :
    picardMap P' P X (picardMap P P' X a) = a := by
  obtain ⟨L, rfl⟩ := P.surj a
  rw [picardMap_cl, picardMap_cl]

theorem picardMap_zero (P P' : Picard) (X : Scheme.{0}) : picardMap P P' X 0 = 0 := by
  have h := picardMap_sub P P' (0 : P.Pic X) 0
  rw [sub_self, sub_self] at h
  exact h

theorem picardMap_neg (P P' : Picard) {X : Scheme.{0}} (c : P.Pic X) :
    picardMap P P' X (-c) = - picardMap P P' X c := by
  have h := picardMap_sub P P' (0 : P.Pic X) c
  rw [zero_sub, picardMap_zero, zero_sub] at h
  exact h

theorem picardMap_add (P P' : Picard) {X : Scheme.{0}} (a b : P.Pic X) :
    picardMap P P' X (a + b) = picardMap P P' X a + picardMap P P' X b := by
  have h := picardMap_sub P P' a (-b)
  rw [sub_neg_eq_add, picardMap_neg, sub_neg_eq_add] at h
  exact h

/-- Any two `Picard` structures are canonically isomorphic, compatibly with `cl`. -/
noncomputable def picardEquiv (P P' : Picard) (X : Scheme.{0}) : P.Pic X ≃+ P'.Pic X where
  toFun := picardMap P P' X
  invFun := picardMap P' P X
  left_inv := picardMap_inv P P'
  right_inv := picardMap_inv P' P
  map_add' := picardMap_add P P'

theorem picardEquiv_cl (P P' : Picard) {X : Scheme.{0}} (L : Line X) :
    picardEquiv P P' X (P.cl L) = P'.cl L := picardMap_cl P P' L

/-- Uniqueness: any additive map commuting with `cl` is `picardEquiv`. -/
theorem picardEquiv_unique (P P' : Picard) (X : Scheme.{0}) (φ : P.Pic X → P'.Pic X)
    (hφ : ∀ L : Line X, φ (P.cl L) = P'.cl L) (a : P.Pic X) : φ a = picardEquiv P P' X a := by
  obtain ⟨L, rfl⟩ := P.surj a
  rw [hφ, picardEquiv_cl]

/-- A `Picard` with a trivial group at `X` exists only if all cocycles on `X` are cohomologous. -/
theorem picard_subsingleton_iff (P : Picard) (X : Scheme.{0}) :
    Subsingleton (P.Pic X) ↔ ∀ L M : Line X, Coboundary (ratio L M) := by
  constructor
  · intro h L M
    exact (P.iso L M).mp (Subsingleton.elim _ _)
  · intro h
    refine ⟨fun a b => ?_⟩
    obtain ⟨L, rfl⟩ := P.surj a
    obtain ⟨M, rfl⟩ := P.surj b
    exact (P.iso L M).mpr (h L M)

/-- `pull` is determined by `pull_cl`. -/
theorem picard_pull_unique (P : Picard) {X Y : Scheme.{0}} (f : X ⟶ Y) (L : Line Y) (M : Line X)
    (hM : M.toAtlas = inverseImage f L) : P.pull f (P.cl L) = P.cl M := by
  obtain ⟨M', hM', h⟩ := P.pull_cl f L
  rw [h, line_ext M M' (hM.trans hM'.symm)]

/-! ### Adic -/

section AdicPin

variable {ℓ : ℕ} [Fact ℓ.Prime] {i : ℕ}

/-- The projections of `HZ X` are jointly injective. -/
theorem adic_proj_inj (h : Adic ℓ i) {X : Scheme.{0}} (x y : h.HZ X)
    (hxy : ∀ n, h.proj n x = h.proj n y) : x = y := by
  obtain ⟨z, -, hz⟩ := h.limit (fun n => h.proj n x) (fun n => h.compat x n)
  exact (hz x (fun _ => rfl)).trans (hz y (fun n => (hxy n).symm)).symm

/-- `HZ X` is in bijection with the compatible families: it is the inverse limit. -/
noncomputable def adicEquiv (h : Adic ℓ i) (X : Scheme.{0}) :
    h.HZ X ≃ {y : ∀ n, H (h.F X n) i // ∀ n, Sheaf.H.map (h.lower X n) i (y (n+1)) = y n} where
  toFun x := ⟨fun n => h.proj n x, fun n => h.compat x n⟩
  invFun y := Classical.choose (h.limit y.1 y.2).exists
  left_inv x := adic_proj_inj h _ _
    (Classical.choose_spec (h.limit (fun n => h.proj n x) (fun n => h.compat x n)).exists)
  right_inv y := Subtype.ext (funext (Classical.choose_spec (h.limit y.1 y.2).exists))

/-- So `HZ X` is trivial only if the only compatible family is the zero family. -/
theorem adic_HZ_subsingleton_iff (h : Adic ℓ i) (X : Scheme.{0}) :
    Subsingleton (h.HZ X) ↔
      Subsingleton {y : ∀ n, H (h.F X n) i // ∀ n, Sheaf.H.map (h.lower X n) i (y (n+1)) = y n} :=
  (adicEquiv h X).subsingleton_congr

/-- The `ℤ_ℓ`-action is determined by `smul`. -/
theorem adic_smul_unique (h : Adic ℓ i) {X : Scheme.{0}} (a : ℤ_[ℓ]) (x x' : h.HZ X)
    (hx : ∀ n, h.proj n x' = (a.toZModPow n).val • h.proj n x) : x' = a • x :=
  adic_proj_inj h _ _ (fun n => (hx n).trans (h.smul a n x).symm)

/-- `pullZ` is determined by `pullZ_proj`. -/
theorem adic_pullZ_unique (h : Adic ℓ i) {X Y : Scheme.{0}} (f : X ⟶ Y) (x : h.HZ Y) (z : h.HZ X)
    (hz : ∀ n, h.proj n z = (h.invImage f).pull (h.coeff f n) i (h.proj n x)) : z = h.pullZ f x :=
  adic_proj_inj h _ _ (fun n => (hz n).trans (h.pullZ_proj f x n).symm)

/-- A zero `pullZ` is possible only if every level pullback of every limit class vanishes. -/
theorem adic_pullZ_zero_iff (h : Adic ℓ i) {X Y : Scheme.{0}} (f : X ⟶ Y) (x : h.HZ Y) :
    h.pullZ f x = 0 ↔ ∀ n, (h.invImage f).pull (h.coeff f n) i (h.proj n x) = 0 := by
  constructor
  · intro h0 n
    rw [← h.pullZ_proj, h0, map_zero]
  · intro h0
    refine adic_proj_inj h _ _ (fun n => ?_)
    rw [h.pullZ_proj, h0, map_zero]

end AdicPin

/-! ### Kummer -/

section KummerPin

variable {ℓ : ℕ} [Fact ℓ.Prime] {P : Picard}

/-- `lower` is determined by `transition` and `mono`. -/
theorem kummer_lower_unique (T : Kummer P ℓ) (X : Scheme.{0}) (n : ℕ)
    (l' : T.F X (n+1) ⟶ T.F X n) (hl : l' ≫ T.incl X n = ℓ • T.incl X (n+1)) :
    l' = T.lower X n := by
  haveI := T.mono X n
  exact (cancel_mono (T.incl X n)).mp (hl.trans (T.transition X n).symm)

/-- `F X n` with `incl` is a kernel of multiplication by `ℓ^n` on the unit sheaf. -/
noncomputable def kummer_F_isKernel (T : Kummer P ℓ) (X : Scheme.{0}) (n : ℕ) :
    IsLimit (KernelFork.ofι (T.incl X n) (T.zero X n)) :=
  haveI := T.mono X n
  (T.kernel X n).fIsKernel

/-- If `F X n` is a zero sheaf then multiplication by `ℓ^n` on the unit sheaf is a monomorphism. -/
theorem kummer_F_zero_imp (T : Kummer P ℓ) (X : Scheme.{0}) (n : ℕ) (hz : IsZero (T.F X n)) :
    Mono (ℓ ^ n • 𝟙 (T.g X).sheaf) :=
  (T.kernel X n).mono_g (hz.eq_of_src _ _)

/-- `c1` is determined by `c1_proj`. -/
theorem kummer_c1_unique (T : Kummer P ℓ) {X : Scheme.{0}} (h : IsUnit (ℓ : Γ(X, ⊤))) (x : P.Pic X)
    (z : T.HZ X) (hz : ∀ n, T.proj n z = (T.picIso X x).comp (T.ses h n).extClass rfl) :
    z = T.c1 h x :=
  adic_proj_inj T.toAdic _ _ (fun n => (hz n).trans (T.c1_proj h x n).symm)

/-- `picIso` is determined on every class by `picIso_cl`, PROVIDED the extension class of a line is
determined by the line (hypothesis `hext`: classical, not formalized here). -/
theorem kummer_picIso_unique (T : Kummer P ℓ) (X : Scheme.{0})
    (hext : ∀ (L : Line X) (e e' : Extension (T.g X) L), e.ses.extClass = e'.ses.extClass)
    (φ : P.Pic X → H (T.g X).sheaf 1)
    (hφ : ∀ L : Line X, ∃ e : Extension (T.g X) L, φ (P.cl L) = e.ses.extClass)
    (x : P.Pic X) : φ x = T.picIso X x := by
  obtain ⟨L, rfl⟩ := P.surj x
  obtain ⟨e, he⟩ := hφ L
  obtain ⟨e', he'⟩ := T.picIso_cl L
  rw [he, he']
  exact hext L e e'

end KummerPin

end Audit

#print axioms Audit.picardEquiv
#print axioms Audit.picardEquiv_cl
#print axioms Audit.picardEquiv_unique
#print axioms Audit.picard_subsingleton_iff
#print axioms Audit.picard_pull_unique
#print axioms Audit.adic_proj_inj
#print axioms Audit.adicEquiv
#print axioms Audit.adic_HZ_subsingleton_iff
#print axioms Audit.adic_smul_unique
#print axioms Audit.adic_pullZ_unique
#print axioms Audit.adic_pullZ_zero_iff
#print axioms Audit.kummer_lower_unique
#print axioms Audit.kummer_F_isKernel
#print axioms Audit.kummer_F_zero_imp
#print axioms Audit.kummer_c1_unique
#print axioms Audit.kummer_picIso_unique
