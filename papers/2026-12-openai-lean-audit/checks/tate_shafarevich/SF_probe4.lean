import ComparatorChallenges.ShaFiniteness

open CategoryTheory TopRep ContRepresentation

namespace ShaAudit

universe u v w

variable {k : Type u} {G H : Type v} [Ring k] [TopologicalSpace k]
  [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
  [Group H] [TopologicalSpace H] [IsTopologicalGroup H]

/-- F1. any map on cohomology induced by `φ` and an `H`-morphism `f : res φ A ⟶ Y`
factors through the map with `f = 𝟙` (the one the challenge file uses). -/
theorem map_eq_comp (φ : H →ₜ* G) (A : TopRep.{max v w} k G) (Y : TopRep.{max v w} k H)
    (f : TopRep.res (φ : H →* G) A ⟶ Y) (n : ℕ) :
    ContinuousCohomology.map φ f n =
      ContinuousCohomology.map φ (𝟙 (TopRep.res (φ : H →* G) A)) n ≫
        ContinuousCohomology.map (X := TopRep.res (φ : H →* G) A) (ContinuousMonoidHom.id H) f n := by
  have h := ContinuousCohomology.map_comp (X := A) (Y := TopRep.res (φ : H →* G) A) (Z := Y)
    φ (ContinuousMonoidHom.id H) (𝟙 _) f n
  rw [← h]
  rfl

/-- F2. hence the challenge file's local condition (kernel for `f = 𝟙`, coefficients `res φ A`)
is contained in the kernel for every other coefficient module `Y` receiving `res φ A`. -/
theorem ker_res_le (φ : H →ₜ* G) (A : TopRep.{max v w} k G) (Y : TopRep.{max v w} k H)
    (f : TopRep.res (φ : H →* G) A ⟶ Y) (n : ℕ) :
    (ContinuousCohomology.map φ (𝟙 (TopRep.res (φ : H →* G) A)) n).hom.toAddMonoidHom.ker ≤
      (ContinuousCohomology.map φ f n).hom.toAddMonoidHom.ker := by
  intro x hx
  rw [AddMonoidHom.mem_ker] at hx ⊢
  rw [map_eq_comp φ A Y f n]
  change (ContinuousCohomology.map (X := TopRep.res (φ : H →* G) A) (ContinuousMonoidHom.id H) f n).hom
    ((ContinuousCohomology.map φ (𝟙 (TopRep.res (φ : H →* G) A)) n).hom x) = 0
  have hx' : (ContinuousCohomology.map φ (𝟙 (TopRep.res (φ : H →* G) A)) n).hom x = 0 := hx
  rw [hx', map_zero]

end ShaAudit

#print axioms ShaAudit.map_eq_comp
#print axioms ShaAudit.ker_res_le
