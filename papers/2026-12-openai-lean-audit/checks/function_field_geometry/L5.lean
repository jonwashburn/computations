import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L5 (ffbsd_geometry; L4 plus trivial-line checks): L2's `Dual` lemmas together with L3's proof that `P.pull` is
functorial for every `P : Picard`, giving UNCONDITIONAL statements about `Dual`. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry
open MonoidalCategory CartesianMonoidalCategory MonObj Filter
open scoped Topology

namespace OAI.ArithmeticGeometry.FunctionField

section PullAudit

variable {X Y Z : Scheme.{0}}

/-- attempt 1: is the pulled-back atlas along the identity the atlas itself, by `rfl`? -/
theorem audit_inverseImage_id (L : Line X) : inverseImage (𝟙 X) L = L.toAtlas := rfl

/-- attempt 2: is the atlas pulled back twice the atlas pulled back along the composite, by `rfl`? -/
theorem audit_inverseImage_comp (f : X ⟶ Y) (g : Y ⟶ Z) (L : Line Z)
    (c : ∀ (i j k x : Y) (hi : x ∈ (inverseImage g L).U i) (hj : x ∈ (inverseImage g L).U j)
      (hk : x ∈ (inverseImage g L).U k),
      germ ((inverseImage g L).g i j) x ⟨hi,hj⟩ * germ ((inverseImage g L).g j k) x ⟨hj,hk⟩ =
        germ ((inverseImage g L).g i k) x ⟨hi,hk⟩) :
    inverseImage f (⟨inverseImage g L, c⟩ : Line Y) = inverseImage (f ≫ g) L := rfl

theorem audit_pull_id (P : Picard) (X : Scheme.{0}) (c : P.Pic X) : P.pull (𝟙 X) c = c := by
  obtain ⟨L, rfl⟩ := P.surj c
  obtain ⟨M, hM, hMeq⟩ := P.pull_cl (𝟙 X) L
  rw [hMeq]
  congr 1
  obtain ⟨a, ca⟩ := M
  obtain ⟨b, cb⟩ := L
  have hab : a = b := hM
  subst hab
  rfl

#print axioms audit_pull_id

theorem audit_pull_comp (P : Picard) (f : X ⟶ Y) (g : Y ⟶ Z) (c : P.Pic Z) :
    P.pull (f ≫ g) c = P.pull f (P.pull g c) := by
  obtain ⟨L, rfl⟩ := P.surj c
  obtain ⟨M, hM, hMeq⟩ := P.pull_cl g L
  obtain ⟨N, hN, hNeq⟩ := P.pull_cl f M
  obtain ⟨N', hN', hN'eq⟩ := P.pull_cl (f ≫ g) L
  rw [hN'eq, hMeq, hNeq]
  congr 1
  obtain ⟨aM, cM⟩ := M
  obtain ⟨aN, cN⟩ := N
  obtain ⟨aN', cN'⟩ := N'
  have h1 : aM = inverseImage g L := hM
  subst h1
  have h2 : aN = inverseImage f ⟨inverseImage g L, cM⟩ := hN
  have h3 : aN' = inverseImage (f ≫ g) L := hN'
  have h4 : inverseImage f (⟨inverseImage g L, cM⟩ : Line Y) = inverseImage (f ≫ g) L := rfl
  have h5 : aN' = aN := h3.trans (h4.symm.trans h2.symm)
  subst h5
  rfl

#print axioms audit_pull_comp

end PullAudit


/-! ### `Dual`: what it pins, assuming only that `P.pull` is functorial

`PullFunctorial P` is NOT a field of `Picard`; it is stated here as an explicit hypothesis.
(Mathematically it follows from `surj`, `iso` and `pull_cl`; that derivation belongs to the part
auditing lines 78-89.) -/

structure PullFunctorial (P : Picard) : Prop where
  id : ∀ (X : Scheme.{0}) (c : P.Pic X), P.pull (𝟙 X) c = c
  comp : ∀ {X Y Z : Scheme.{0}} (f : X ⟶ Y) (g : Y ⟶ Z) (c : P.Pic Z),
    P.pull (f ≫ g) c = P.pull f (P.pull g c)

section DualAudit

variable {K : Type} [Field K] (P : Picard) (A : AV K)

theorem audit_reindex_comp (hP : PullFunctorial P) {S T U : Over (Spec (.of K))}
    (f : S ⟶ T) (g : T ⟶ U) (c : P.Pic (A.obj ⊗ U).left) :
    reindex P A (f ≫ g) c = reindex P A f (reindex P A g c) := by
  unfold reindex
  rw [MonoidalCategory.whiskerLeft_comp, Over.comp_left, hP.comp]

theorem audit_reindex_id (hP : PullFunctorial P) {T : Over (Spec (.of K))}
    (c : P.Pic (A.obj ⊗ T).left) : reindex P A (𝟙 T) c = c := by
  unfold reindex
  rw [MonoidalCategory.whiskerLeft_id, Over.id_left, hP.id]

/-- `Family0` is stable under base change of the parameter scheme -/
theorem audit_family0_reindex (hP : PullFunctorial P) {S T : Over (Spec (.of K))} (f : S ⟶ T)
    (F : P.Pic (A.obj ⊗ T).left) (hF : Family0 P A F) : Family0 P A (reindex P A f F) := by
  refine ⟨?_, ?_⟩
  · have e : lift (toUnit S ≫ η[A.obj]) (𝟙 S) ≫ A.obj ◁ f =
        f ≫ lift (toUnit T ≫ η[A.obj]) (𝟙 T) := by
      refine CartesianMonoidalCategory.hom_ext _ _ ?_ ?_ <;> simp
    have e' : (lift (toUnit S ≫ η[A.obj]) (𝟙 S)).left ≫ (A.obj ◁ f).left =
        f.left ≫ (lift (toUnit T ≫ η[A.obj]) (𝟙 T)).left := by
      rw [← Over.comp_left, e, Over.comp_left]
    unfold reindex
    rw [← hP.comp, e', hP.comp, hF.1, map_zero]
  · intro Ω _ _ i t
    rw [← audit_reindex_comp P A hP]
    exact hF.2 Ω i (t ≫ f)

#print axioms audit_family0_reindex

/-- Any two `Dual` pairs for the same `A` are isomorphic by an isomorphism of `K`-schemes that
matches the two classes and the two multiplications. -/
theorem audit_dual_unique (hP : PullFunctorial P) {D D' : AV K}
    {L : P.Pic (A.obj ⊗ D.obj).left} {L' : P.Pic (A.obj ⊗ D'.obj).left}
    (h : Dual P A D L) (h' : Dual P A D' L') :
    ∃ e : D.obj ≅ D'.obj, reindex P A e.hom L' = L ∧ reindex P A e.inv L = L' ∧
      μ[D.obj] ≫ e.hom = (e.hom ⊗ₘ e.hom) ≫ μ[D'.obj] := by
  obtain ⟨g, hg, -⟩ := h'.2.1 D.obj L h.1
  obtain ⟨f, hf, -⟩ := h.2.1 D'.obj L' h'.1
  have hgf : g ≫ f = 𝟙 _ := by
    refine (h.2.1 D.obj L h.1).unique ?_ ?_
    · rw [audit_reindex_comp P A hP, hf, hg]
    · exact audit_reindex_id P A hP _
  have hfg : f ≫ g = 𝟙 _ := by
    refine (h'.2.1 D'.obj L' h'.1).unique ?_ ?_
    · rw [audit_reindex_comp P A hP, hg, hf]
    · exact audit_reindex_id P A hP _
  refine ⟨⟨g, f, hgf, hfg⟩, hg, hf, ?_⟩
  have e1 : reindex P A ((g ⊗ₘ g) ≫ μ[D'.obj]) L' =
      reindex P A (fst D.obj D.obj) L + reindex P A (snd D.obj D.obj) L := by
    rw [audit_reindex_comp P A hP, h'.2.2, map_add, ← audit_reindex_comp P A hP,
      ← audit_reindex_comp P A hP, tensorHom_fst, tensorHom_snd, audit_reindex_comp P A hP,
      audit_reindex_comp P A hP, hg]
  have e2 : reindex P A (μ[D.obj] ≫ g) L' =
      reindex P A (fst D.obj D.obj) L + reindex P A (snd D.obj D.obj) L := by
    rw [audit_reindex_comp P A hP, hg, h.2.2]
  exact (h'.2.1 (D.obj ⊗ D.obj) (reindex P A (μ[D.obj] ≫ g) L')
    (audit_family0_reindex P A hP _ _ h'.1)).unique rfl (e1.trans e2.symm)

#print axioms audit_dual_unique

/-- For a fixed `D`, the class is NOT unique: the pullback of a `Dual` class along the inverse map
of `D` (the inverse Poincare class) satisfies `Dual` again with the same `D`. -/
theorem audit_dual_inv (hP : PullFunctorial P) {D : AV K}
    {L : P.Pic (A.obj ⊗ D.obj).left} (h : Dual P A D L) :
    Dual P A D (reindex P A ι[D.obj] L) := by
  have hιι : ι[D.obj] ≫ ι[D.obj] = 𝟙 _ := GrpObj.inv_comp_inv _
  have hμι : μ[D.obj] ≫ ι[D.obj] = (ι[D.obj] ⊗ₘ ι[D.obj]) ≫ μ[D.obj] :=
    IsMonHom.mul_hom ι[D.obj]
  refine ⟨audit_family0_reindex P A hP _ _ h.1, fun T F hF => ?_, ?_⟩
  · obtain ⟨f, hf, hu⟩ := h.2.1 T F hF
    refine ⟨f ≫ ι[D.obj], ?_, fun f' hf' => ?_⟩
    · show reindex P A (f ≫ ι[D.obj]) (reindex P A ι[D.obj] L) = F
      rw [← audit_reindex_comp P A hP, Category.assoc, hιι, Category.comp_id, hf]
    · have hf'' : reindex P A (f' ≫ ι[D.obj]) L = F := by
        rw [audit_reindex_comp P A hP]; exact hf'
      have : f' ≫ ι[D.obj] = f := hu _ hf''
      rw [← this, Category.assoc, hιι, Category.comp_id]
  · rw [← audit_reindex_comp P A hP, hμι, audit_reindex_comp P A hP, h.2.2, map_add,
      ← audit_reindex_comp P A hP, ← audit_reindex_comp P A hP, tensorHom_fst, tensorHom_snd,
      audit_reindex_comp P A hP, audit_reindex_comp P A hP]

#print axioms audit_dual_inv

/-- Clauses 1 and 2 of `Dual` do not mention the group structure of `D`: OBSERVED from the
definition; this lemma just restates `Dual` with the third clause split off. -/
theorem audit_dual_iff {D : AV K} (L : P.Pic (A.obj ⊗ D.obj).left) :
    Dual P A D L ↔
      (Family0 P A L ∧
        (∀ (T : Over (Spec (.of K))) (F : P.Pic (A.obj ⊗ T).left),
          Family0 P A F → ∃! f : T ⟶ D.obj, reindex P A f L = F)) ∧
      reindex P A μ[D.obj] L = reindex P A (fst _ _) L + reindex P A (snd _ _) L :=
  ⟨fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩, fun h => ⟨h.1.1, h.1.2, h.2⟩⟩

#print axioms audit_dual_iff

/-- consequence of clause 3: a `Dual` class is trivial along `A × 0_D` -/
theorem audit_dual_trivial_at_zero (hP : PullFunctorial P) {D : AV K}
    {L : P.Pic (A.obj ⊗ D.obj).left} (h : Dual P A D L) :
    reindex P A η[D.obj] L = 0 := by
  have key : reindex P A (lift η[D.obj] η[D.obj] ≫ μ[D.obj]) L =
      reindex P A η[D.obj] L + reindex P A η[D.obj] L := by
    rw [audit_reindex_comp P A hP, h.2.2, map_add, ← audit_reindex_comp P A hP,
      ← audit_reindex_comp P A hP, lift_fst, lift_snd]
  have hηη : lift η[D.obj] η[D.obj] ≫ μ[D.obj] = η[D.obj] := by
    have h1 : (η[D.obj] * η[D.obj] : 𝟙_ (Over (Spec (.of K))) ⟶ D.obj) = η[D.obj] := by
      rw [MonObj.one_eq_one]; exact _root_.mul_one _
    exact h1
  rw [hηη] at key
  have h3 : reindex P A η[D.obj] L + reindex P A η[D.obj] L = reindex P A η[D.obj] L + 0 := by
    rw [add_zero]; exact key.symm
  exact add_left_cancel h3

#print axioms audit_dual_trivial_at_zero

end DualAudit


/-! ### unconditional corollaries -/

theorem audit_pullFunctorial (P : Picard) : PullFunctorial P :=
  ⟨fun X c => audit_pull_id P X c, fun f g c => audit_pull_comp P f g c⟩

#print axioms audit_pullFunctorial

section Uncond

variable {K : Type} [Field K] (P : Picard) (A : AV K)

/-- UNCONDITIONAL: any two `Dual` pairs for `A` are isomorphic, matching classes and
multiplications. -/
theorem audit_dual_unique_uncond {D D' : AV K}
    {L : P.Pic (A.obj ⊗ D.obj).left} {L' : P.Pic (A.obj ⊗ D'.obj).left}
    (h : Dual P A D L) (h' : Dual P A D' L') :
    ∃ e : D.obj ≅ D'.obj, reindex P A e.hom L' = L ∧ reindex P A e.inv L = L' ∧
      μ[D.obj] ≫ e.hom = (e.hom ⊗ₘ e.hom) ≫ μ[D'.obj] :=
  audit_dual_unique P A (audit_pullFunctorial P) h h'

#print axioms audit_dual_unique_uncond

/-- UNCONDITIONAL: with the same `D`, the inverse class is again a `Dual` class. -/
theorem audit_dual_inv_uncond {D : AV K} {L : P.Pic (A.obj ⊗ D.obj).left}
    (h : Dual P A D L) : Dual P A D (reindex P A ι[D.obj] L) :=
  audit_dual_inv P A (audit_pullFunctorial P) h

#print axioms audit_dual_inv_uncond

/-- UNCONDITIONAL: the inverse class is the negative class (so `F` and `-F` are both `Dual`
classes for the same `D`). -/
theorem audit_dual_neg_uncond {D : AV K} {L : P.Pic (A.obj ⊗ D.obj).left}
    (h : Dual P A D L) : reindex P A ι[D.obj] L = -L := by
  have hP := audit_pullFunctorial P
  -- pull clause 3 back along (id, inv) : D ⟶ D ⊗ D
  have key : reindex P A (lift (𝟙 D.obj) ι[D.obj] ≫ μ[D.obj]) L =
      L + reindex P A ι[D.obj] L := by
    rw [audit_reindex_comp P A hP, h.2.2, map_add, ← audit_reindex_comp P A hP,
      ← audit_reindex_comp P A hP, lift_fst, lift_snd, audit_reindex_id P A hP]
  have hinv : lift (𝟙 D.obj) ι[D.obj] ≫ μ[D.obj] = toUnit D.obj ≫ η[D.obj] :=
    GrpObj.right_inv D.obj
  rw [hinv, audit_reindex_comp P A hP, audit_dual_trivial_at_zero P A hP h, map_zero] at key
  exact (neg_eq_of_add_eq_zero_right key.symm).symm

#print axioms audit_dual_neg_uncond

theorem audit_dual_trivial_at_zero_uncond {D : AV K} {L : P.Pic (A.obj ⊗ D.obj).left}
    (h : Dual P A D L) : reindex P A η[D.obj] L = 0 :=
  audit_dual_trivial_at_zero P A (audit_pullFunctorial P) h

#print axioms audit_dual_trivial_at_zero_uncond

/-- UNCONDITIONAL: if `(D, L)` is a `Dual` pair then so is `(D, -L)`: the theorem's
"for every D F, Dual P A D F" ranges over both signs of the Poincare class on the same `D`. -/
theorem audit_dual_negClass {D : AV K} {L : P.Pic (A.obj ⊗ D.obj).left}
    (h : Dual P A D L) : Dual P A D (-L) := by
  have h2 := audit_dual_inv_uncond P A h
  rwa [audit_dual_neg_uncond P A h] at h2

#print axioms audit_dual_negClass

end Uncond

/-! ### `orderAt` on the trivial line is Mathlib's `Scheme.ord`; `Degrees` forces the product formula -/

section TrivLine

/-- the trivial line: the chart `⊤` at every point, transition units `1` -/
def auditTrivLine (X : Scheme.{0}) : Line X where
  U _ := ⊤
  mem _ := trivial
  g _ _ := 1
  cocycle := by intros; simp [germ]

theorem audit_ord_one {X : Scheme.{0}} [AlgebraicGeometry.IsIntegral X] [IsLocallyNoetherian X]
    (z : X) : X.ord (1 : X.functionField) z = 0 := by
  have h := Scheme.ord_mul (X := X) (x := z) (f := 1) (g := 1) one_ne_zero one_ne_zero
  rw [_root_.mul_one] at h
  omega

theorem audit_orderAt_triv {B : Curve} [B.Good] (a : B.X.functionFieldˣ) (v : B.Place) :
    Curve.orderAt (auditTrivLine B.X) a v = B.X.ord (a : B.X.functionField) v.x := by
  unfold Curve.orderAt
  have h1 : ∀ (h : genericPoint B.X ∈
      (auditTrivLine B.X).U v.x ⊓ (auditTrivLine B.X).U (genericPoint B.X)),
      germ ((auditTrivLine B.X).g v.x (genericPoint B.X)) (genericPoint B.X) h = 1 := by
    intro h
    show Units.map _ 1 = 1
    exact map_one _
  have key : ∀ (u : (B.X.functionField)ˣ), u = 1 →
      B.X.ord ((a : B.X.functionField) * (u : B.X.functionField)) v.x =
        B.X.ord (a : B.X.functionField) v.x := by
    rintro u rfl
    rw [Units.val_one, _root_.mul_one]
  exact key _ (h1 _)

#print axioms audit_orderAt_triv

/-- any `Degrees` structure forces the product formula for Mathlib's order of vanishing -/
theorem audit_product_formula {B : Curve} [B.Good] {P : Picard} (d : B.Degrees P)
    (a : B.X.functionFieldˣ) :
    ∑ᶠ v : B.Place, Real.log v.q * (B.X.ord (a : B.X.functionField) v.x : ℝ) = 0 := by
  have h1 := d.log_normalization (auditTrivLine B.X) a
  have h2 := d.log_normalization (auditTrivLine B.X) 1
  simp only [audit_orderAt_triv] at h1 h2
  rw [← h1, h2]
  simp [audit_ord_one]

#print axioms audit_product_formula

/-- the degree of the trivial class is zero -/
theorem audit_degree_triv {B : Curve} [B.Good] {P : Picard} (d : B.Degrees P) :
    d.degree (P.cl (auditTrivLine B.X)) = 0 := by
  have h2 := d.log_normalization (auditTrivLine B.X) 1
  simp only [audit_orderAt_triv] at h2
  rw [h2]
  simp [audit_ord_one]

#print axioms audit_degree_triv

end TrivLine

end OAI.ArithmeticGeometry.FunctionField
