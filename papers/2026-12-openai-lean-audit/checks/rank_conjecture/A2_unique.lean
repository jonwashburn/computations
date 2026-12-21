import ComparatorChallenges.BSD

/-!
A2. The only object the prover chooses in `weakBSD` is the function `L`.
This file shows that the order of `L` at 1 does not depend on the choice.
-/

open Filter Topology

namespace Audit

/-- Two functions meromorphic on all of ℂ that agree with the same `f` on `Re s > 3/2`
have the same `meromorphicOrderAt` at every point, in particular at 1. -/
theorem order_unique_of_agree (f L₁ L₂ : ℂ → ℂ) (h₁ : Meromorphic L₁) (h₂ : Meromorphic L₂)
    (e₁ : ∀ s : ℂ, 3 / 2 < s.re → L₁ s = f s) (e₂ : ∀ s : ℂ, 3 / 2 < s.re → L₂ s = f s)
    (w : ℂ) :
    meromorphicOrderAt L₁ w = meromorphicOrderAt L₂ w := by
  have hg : MeromorphicOn (L₁ - L₂) Set.univ := fun x _ => (h₁ x).sub (h₂ x)
  have hopen : IsOpen {s : ℂ | 3 / 2 < s.re} := isOpen_lt continuous_const Complex.continuous_re
  have h2mem : (2 : ℂ) ∈ {s : ℂ | 3 / 2 < s.re} := by
    show (3 / 2 : ℝ) < (2 : ℂ).re
    norm_num
  have hev : ∀ᶠ z in 𝓝 (2 : ℂ), (L₁ - L₂) z = 0 := by
    filter_upwards [hopen.mem_nhds h2mem] with z hz
    have hz' : 3 / 2 < z.re := hz
    simp [e₁ z hz', e₂ z hz']
  have htop2 : meromorphicOrderAt (L₁ - L₂) 2 = ⊤ :=
    meromorphicOrderAt_eq_top_iff.2 (hev.filter_mono nhdsWithin_le_nhds)
  have htopw : meromorphicOrderAt (L₁ - L₂) w = ⊤ :=
    hg.meromorphicOrderAt_eq_top_of_isPreconnected isPreconnected_univ
      (Set.mem_univ _) (Set.mem_univ _) htop2
  have hevw : ∀ᶠ z in 𝓝[≠] w, (L₁ - L₂) z = 0 := meromorphicOrderAt_eq_top_iff.1 htopw
  apply meromorphicOrderAt_congr
  filter_upwards [hevw] with z hz
  have : L₁ z - L₂ z = 0 := hz
  exact sub_eq_zero.mp this

/-- Any two witnesses of `HasMeromorphicContinuation E` have the same order at 1. -/
theorem continuation_order_unique {K : Type*} [Field K] [NumberField K] (E : WeierstrassCurve K)
    {L₁ L₂ : ℂ → ℂ} (h₁ : HasseWeil.HasMeromorphicContinuation E L₁)
    (h₂ : HasseWeil.HasMeromorphicContinuation E L₂) :
    meromorphicOrderAt L₁ 1 = meromorphicOrderAt L₂ 1 :=
  order_unique_of_agree E.LSeries L₁ L₂ h₁.1 h₂.1 h₁.2 h₂.2 1

/-- So the existential in `WeakBSD` is equivalent to the universal form:
a continuation exists, and EVERY continuation has order equal to the rank. -/
theorem weakBSD_iff_forall {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) :
    WeierstrassCurve.Affine.NumberField.WeakBSD E ↔
      (∃ L : ℂ → ℂ, HasseWeil.HasMeromorphicContinuation E L) ∧
      ∀ L : ℂ → ℂ, HasseWeil.HasMeromorphicContinuation E L →
        meromorphicOrderAt L 1 = Module.finrank ℤ E.Point := by
  constructor
  · rintro ⟨L, hL, hord⟩
    exact ⟨⟨L, hL⟩, fun L' hL' => (continuation_order_unique E hL' hL).trans hord⟩
  · rintro ⟨⟨L, hL⟩, h⟩
    exact ⟨L, hL, h L hL⟩

/-- The cast used on the right-hand side is the honest one: never `⊤`, never negative,
and equal to the cast through ℤ. -/
theorem natCast_withTop_int (n : ℕ) :
    ((n : ℕ) : WithTop ℤ) = ((n : ℤ) : WithTop ℤ) ∧ ((n : ℕ) : WithTop ℤ) ≠ ⊤ ∧
      (0 : WithTop ℤ) ≤ ((n : ℕ) : WithTop ℤ) := by
  refine ⟨rfl, WithTop.natCast_ne_top n, ?_⟩
  exact_mod_cast Nat.zero_le n

/-- Injectivity of the cast: the equation in `WeakBSD` determines the natural number. -/
theorem natCast_withTop_int_inj (m n : ℕ) (h : ((m : ℕ) : WithTop ℤ) = ((n : ℕ) : WithTop ℤ)) :
    m = n := by
  exact_mod_cast h

/-- A witness `L` of `WeakBSD` is not locally zero near 1 and has no pole at 1. -/
theorem witness_order_facts {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) (L : ℂ → ℂ)
    (hord : meromorphicOrderAt L 1 = Module.finrank ℤ E.Point) :
    meromorphicOrderAt L 1 ≠ ⊤ ∧ 0 ≤ meromorphicOrderAt L 1 ∧
      ¬ (∀ᶠ z in 𝓝[≠] (1 : ℂ), L z = 0) := by
  have h1 : meromorphicOrderAt L 1 ≠ ⊤ := by rw [hord]; exact WithTop.natCast_ne_top _
  refine ⟨h1, ?_, ?_⟩
  · rw [hord]; exact_mod_cast Nat.zero_le _
  · intro h; exact h1 (meromorphicOrderAt_eq_top_iff.2 h)

/-- Junk direction 1: if the L-series were identically zero on the half-plane
(for example because the Dirichlet series were nowhere summable there), `WeakBSD` would be FALSE,
not trivially true. -/
theorem not_weakBSD_of_LSeries_zero {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) (h0 : ∀ s : ℂ, 3 / 2 < s.re → E.LSeries s = 0) :
    ¬ WeierstrassCurve.Affine.NumberField.WeakBSD E := by
  rintro ⟨L, hL, hord⟩
  have hz : HasseWeil.HasMeromorphicContinuation E (fun _ => (0 : ℂ)) :=
    ⟨fun x => MeromorphicAt.const 0 x, fun s hs => (h0 s hs).symm⟩
  have h := continuation_order_unique E hL hz
  have htop : meromorphicOrderAt (fun _ : ℂ => (0 : ℂ)) 1 = ⊤ :=
    meromorphicOrderAt_eq_top_iff.2 (Eventually.of_forall fun _ => rfl)
  rw [htop] at h
  exact (witness_order_facts E L hord).1 h

/-- Junk direction 2: `WeakBSD E` FORCES absolute convergence of the Dirichlet series on the
whole half-plane `Re s > 3/2`.  (If the series failed to be summable at one point `s₀` there,
`E.LSeries` would be the junk value 0 on the open strip `3/2 < Re s < Re s₀`, every continuation
would be locally zero, and its order at 1 would be `⊤`.) -/
theorem summable_of_weakBSD {K : Type*} [Field K] [NumberField K] [DecidableEq K]
    (E : WeierstrassCurve.Affine K) (hW : WeierstrassCurve.Affine.NumberField.WeakBSD E)
    (s₀ : ℂ) (hs₀ : 3 / 2 < s₀.re) :
    LSeriesSummable (fun n => ((WeierstrassCurve.LFunction E n : ℤ) : ℂ)) s₀ := by
  by_contra hns
  obtain ⟨L, hL, hord⟩ := hW
  -- on the strip 3/2 < re s < re s₀ the series is not summable, so E.LSeries s = 0 there
  have hstrip : ∀ s : ℂ, 3 / 2 < s.re → s.re < s₀.re → L s = 0 := by
    intro s hs hlt
    rw [hL.2 s hs]
    have : ¬ LSeriesSummable (fun n => ((WeierstrassCurve.LFunction E n : ℤ) : ℂ)) s :=
      fun hsum => hns (hsum.of_re_le_re hlt.le)
    exact tsum_eq_zero_of_not_summable this
  -- pick the midpoint of the strip
  set c : ℝ := (3 / 2 + s₀.re) / 2 with hc
  have hc1 : 3 / 2 < c := by rw [hc]; linarith
  have hc2 : c < s₀.re := by rw [hc]; linarith
  have hopen : IsOpen {s : ℂ | 3 / 2 < s.re ∧ s.re < s₀.re} :=
    (isOpen_lt continuous_const Complex.continuous_re).inter
      (isOpen_lt Complex.continuous_re continuous_const)
  have hmem : (c : ℂ) ∈ {s : ℂ | 3 / 2 < s.re ∧ s.re < s₀.re} := by
    show 3 / 2 < (c : ℂ).re ∧ (c : ℂ).re < s₀.re
    simpa using ⟨hc1, hc2⟩
  have hev : ∀ᶠ z in 𝓝 (c : ℂ), L z = 0 := by
    filter_upwards [hopen.mem_nhds hmem] with z hz
    exact hstrip z hz.1 hz.2
  have htopc : meromorphicOrderAt L c = ⊤ :=
    meromorphicOrderAt_eq_top_iff.2 (hev.filter_mono nhdsWithin_le_nhds)
  have hg : MeromorphicOn L Set.univ := fun x _ => hL.1 x
  have htop1 : meromorphicOrderAt L 1 = ⊤ :=
    hg.meromorphicOrderAt_eq_top_of_isPreconnected isPreconnected_univ
      (Set.mem_univ _) (Set.mem_univ _) htopc
  exact (witness_order_facts E L hord).1 htop1

end Audit

#print axioms Audit.order_unique_of_agree
#print axioms Audit.continuation_order_unique
#print axioms Audit.weakBSD_iff_forall
#print axioms Audit.natCast_withTop_int
#print axioms Audit.natCast_withTop_int_inj
#print axioms Audit.witness_order_facts
#print axioms Audit.not_weakBSD_of_LSeries_zero
#print axioms Audit.summable_of_weakBSD
