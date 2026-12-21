import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L2 (ffbsd_geometry): the `Dual` predicate, plus two items redone from L1. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry
open MonoidalCategory CartesianMonoidalCategory MonObj Filter
open scoped Topology

namespace OAI.ArithmeticGeometry.FunctionField

/-! ### redone from L1 -/

/-- the regulator value is unchanged when the pairing is negated (sign of the Poincare class) -/
theorem audit_regulator_neg {K : Type} [Field K] (A D : AV K)
    (h : A.points →+ D.points →+ ℝ) (r : ℝ) (hr : Regulator A D h r) :
    Regulator A D (-h) r := by
  obtain ⟨x, y, hx, hy, rfl⟩ := hr
  refine ⟨x, y, hx, hy, ?_⟩
  have : (Matrix.of fun i j => (-h) (x i) (y j)) = -(Matrix.of fun i j => h (x i) (y j)) := by
    ext i j; simp
  rw [this, Matrix.det_neg, abs_mul, abs_pow, abs_neg, abs_one, one_pow, _root_.one_mul]

#print axioms audit_regulator_neg

/-- the zero abelian variety `Spec K` is in scope: the type `AV K` is inhabited -/
noncomputable def auditTrivialAV (K : Type) [Field K] : AV K where
  obj := 𝟙_ (Over (Spec (.of K)))
  proper := by
    change IsProper (𝟙 (Spec (.of K)))
    infer_instance
  geom := by
    change GeometricallyIntegral (𝟙 (Spec (.of K)))
    refine ⟨fun L _ y Z fst snd hpb => ?_⟩
    have : IsIso snd := hpb.isIso_snd_of_isIso
    have hne : Nonempty (Spec (CommRingCat.of L)) := inferInstance
    obtain ⟨z⟩ := hne
    have : Nonempty Z := ⟨(inv snd) z⟩
    exact isIntegral_of_isOpenImmersion snd

#print axioms auditTrivialAV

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

end OAI.ArithmeticGeometry.FunctionField
