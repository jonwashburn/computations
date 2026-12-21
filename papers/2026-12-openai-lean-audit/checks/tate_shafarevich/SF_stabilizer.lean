import ComparatorChallenges.ShaFiniteness

/-!
The structure `ContRepresentation` does not require the action `G × V → V` to be continuous.
For the Weierstrass representation of the challenge file the action IS continuous for the Krull
topology on `G` and the discrete topology on `V`: every point has an open stabilizer
(the point at infinity is fixed by everything; an affine point `(x, y)` is fixed by the open
subgroup fixing the finite extension `K(x, y)`).  Hence every orbit map is continuous.
-/

open WeierstrassCurve WeierstrassCurve.Affine

namespace ShaAudit

variable {K : Type*} [Field K]

/-- If an open subgroup fixes `P`, the stabilizer of `P` is open. -/
theorem stab_open_aux (A : TopRep ℤ (Field.absoluteGaloisGroup K)) (P : A)
    (U : Subgroup (Field.absoluteGaloisGroup K))
    (hU : IsOpen (U : Set (Field.absoluteGaloisGroup K)))
    (hfix : ∀ u ∈ U, A.ρ u P = P) :
    IsOpen {σ : Field.absoluteGaloisGroup K | A.ρ σ P = P} := by
  let H : Subgroup (Field.absoluteGaloisGroup K) :=
    { carrier := {σ | A.ρ σ P = P}
      mul_mem' := fun {a b} ha hb => by
        show A.ρ (a * b) P = P
        rw [map_mul]
        show A.ρ a (A.ρ b P) = P
        rw [show A.ρ b P = P from hb, show A.ρ a P = P from ha]
      one_mem' := by
        show A.ρ 1 P = P
        rw [map_one]; rfl
      inv_mem' := fun {a} ha => by
        show A.ρ a⁻¹ P = P
        have h1 : A.ρ (a⁻¹ * a) P = P := by rw [inv_mul_cancel, map_one]; rfl
        rw [map_mul] at h1
        have h2 : A.ρ a⁻¹ (A.ρ a P) = P := h1
        rwa [show A.ρ a P = P from ha] at h2 }
  exact Subgroup.isOpen_mono (H₁ := U) (H₂ := H) (fun u hu => hfix u hu) hU

variable (W : Affine K)

/-- Every point of `W(K̄)` has an open stabilizer in the absolute Galois group. -/
theorem stabilizer_open (P : (W⁄(AlgebraicClosure K)).Point) :
    IsOpen {σ : Field.absoluteGaloisGroup K | (W.galoisRepresentation).ρ σ P = P} := by
  cases P with
  | zero =>
    exact stab_open_aux W.galoisRepresentation _ ⊤ isOpen_univ (fun u _ => rfl)
  | some x y h =>
    let L : IntermediateField K (AlgebraicClosure K) := IntermediateField.adjoin K {x, y}
    haveI : FiniteDimensional K L :=
      IntermediateField.finiteDimensional_adjoin (fun z _ => Algebra.IsIntegral.isIntegral z)
    have hU : IsOpen (L.fixingSubgroup : Set Gal(AlgebraicClosure K/K)) :=
      IntermediateField.fixingSubgroup_isOpen L
    refine stab_open_aux W.galoisRepresentation _ L.fixingSubgroup hU ?_
    intro (u : Gal(AlgebraicClosure K/K)) hu
    have hx : u x = x := (IntermediateField.mem_fixingSubgroup_iff L u).mp hu x
      (IntermediateField.subset_adjoin K _ (by simp))
    have hy : u y = y := (IntermediateField.mem_fixingSubgroup_iff L u).mp hu y
      (IntermediateField.subset_adjoin K _ (by simp))
    exact (Point.some.injEq _ _ _ _ _ _).mpr ⟨hx, hy⟩

/-- Consequently every orbit map `σ ↦ σ • P` is continuous (target discrete). -/
theorem orbit_continuous (P : (W⁄(AlgebraicClosure K)).Point) :
    @Continuous (Field.absoluteGaloisGroup K) (W.galoisRepresentation).V _
      (W.galoisRepresentation).hV3 (fun σ => (W.galoisRepresentation).ρ σ P) := by
  letI : TopologicalSpace (W.galoisRepresentation).V := (W.galoisRepresentation).hV3
  haveI : DiscreteTopology (W.galoisRepresentation).V := ⟨rfl⟩
  rw [continuous_discrete_rng]
  intro Q
  rw [isOpen_iff_mem_nhds]
  intro τ (hτ : (W.galoisRepresentation).ρ τ P = Q)
  -- τ • Stab(P) is an open neighbourhood of τ contained in the fibre over Q
  have hS := stabilizer_open W P
  have hmem : (Homeomorph.mulLeft τ) '' {σ | (W.galoisRepresentation).ρ σ P = P} ∈ nhds τ := by
    apply IsOpen.mem_nhds ((Homeomorph.mulLeft τ).isOpenMap _ hS)
    refine ⟨1, ?_, by simp⟩
    show (W.galoisRepresentation).ρ 1 P = P
    rw [map_one]; rfl
  refine Filter.mem_of_superset hmem ?_
  rintro _ ⟨σ, hσ, rfl⟩
  show (W.galoisRepresentation).ρ (τ * σ) P = Q
  rw [map_mul]
  show (W.galoisRepresentation).ρ τ ((W.galoisRepresentation).ρ σ P) = Q
  rw [show (W.galoisRepresentation).ρ σ P = P from hσ, hτ]

end ShaAudit

#print axioms ShaAudit.stabilizer_open
#print axioms ShaAudit.orbit_continuous
