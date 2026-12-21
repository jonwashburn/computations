import ComparatorChallenges.FunctionFieldBSD

/-! Lemma file L3 (ffbsd_geometry): is `P.pull` functorial for EVERY `P : Picard`?
(The hypothesis `PullFunctorial` of L2.)  Uses only the fields `surj` and `pull_cl`. -/

set_option autoImplicit false

open CategoryTheory Limits Opposite AlgebraicGeometry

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

end OAI.ArithmeticGeometry.FunctionField
