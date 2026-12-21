import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L7 (ffbsd_geometry): `Completions` is pinned up to isomorphism: for two inhabitants
there are ring isomorphisms of the `Ohat` and of the `Kv` that match `completeIso`, the algebra
maps and the localization maps from the function field. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry

namespace OAI.ArithmeticGeometry.FunctionField

section
variable (B : Curve) [B.Good]

theorem audit_localization_unique
    (C : @Curve.Completions B B.canonical) (v : B.Place)
    (f : B.X.functionField →+* @Curve.Completions.Kv B B.canonical C v)
    (hf : ∀ a : v.stalk, f (algebraMap v.stalk B.X.functionField a) =
      algebraMap (@Curve.Completions.Ohat B B.canonical C v) (@Curve.Completions.Kv B B.canonical C v)
        (@Curve.Completions.completeIso B B.canonical C v (algebraMap _ _ a))) :
    f = @Curve.Completions.localization B B.canonical C v := by
  let _ : B.Generic := B.canonical
  refine IsLocalization.ringHom_ext (nonZeroDivisors v.stalk) ?_
  ext a
  simp only [RingHom.comp_apply]
  rw [hf a]
  exact (Curve.Completions.compatible v a).symm

theorem audit_completions_unique (C C' : @Curve.Completions B B.canonical) (v : B.Place) :
    ∃ (e : @Curve.Completions.Ohat B B.canonical C v ≃+*
          @Curve.Completions.Ohat B B.canonical C' v)
      (e' : @Curve.Completions.Kv B B.canonical C v ≃+*
          @Curve.Completions.Kv B B.canonical C' v),
      (∀ z, e (@Curve.Completions.completeIso B B.canonical C v z) =
            @Curve.Completions.completeIso B B.canonical C' v z) ∧
      (∀ x, e' (algebraMap _ _ x) = algebraMap _ _ (e x)) ∧
      (∀ a : B.X.functionField, e' (@Curve.Completions.localization B B.canonical C v a) =
            @Curve.Completions.localization B B.canonical C' v a) := by
  have hfr := @Curve.Completions.fraction B B.canonical C v
  have hfr' := @Curve.Completions.fraction B B.canonical C' v
  let e := (@Curve.Completions.completeIso B B.canonical C v).symm.trans
    (@Curve.Completions.completeIso B B.canonical C' v)
  let e' : @Curve.Completions.Kv B B.canonical C v ≃+*
      @Curve.Completions.Kv B B.canonical C' v :=
    IsFractionRing.ringEquivOfRingEquiv e
  have he : ∀ z, e (@Curve.Completions.completeIso B B.canonical C v z) =
      @Curve.Completions.completeIso B B.canonical C' v z := fun z => by simp [e]
  have he' : ∀ x, e' (algebraMap _ _ x) = algebraMap _ _ (e x) :=
    fun x => IsFractionRing.ringEquivOfRingEquiv_algebraMap e x
  refine ⟨e, e', he, he', fun a => ?_⟩
  have key := audit_localization_unique B C' v
    (e'.toRingHom.comp (@Curve.Completions.localization B B.canonical C v)) (fun a => ?_)
  · exact RingHom.congr_fun key a
  · rw [RingHom.comp_apply]
    have hc := @Curve.Completions.compatible B B.canonical C v a
    change e'.toRingHom ((@Curve.Completions.localization B B.canonical C v)
      ((@Curve.Generic.incl B B.canonical v) a)) = _
    rw [hc]
    change e' (algebraMap _ _ _) = _
    rw [he', he]

#print axioms audit_completions_unique

end

end OAI.ArithmeticGeometry.FunctionField
