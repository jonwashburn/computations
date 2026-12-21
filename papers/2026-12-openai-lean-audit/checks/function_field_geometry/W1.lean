import ComparatorChallenges.FunctionFieldBSD
import OAI.NumberTheory.Transcendence.Geo.Proj.Dimension
import OAI.NumberTheory.Transcendence.Geo.Smooth.Dimension
import OAI.NumberTheory.Transcendence.Deep.ProjectiveLine.Smooth

/-! Witness file W1 (ffbsd_geometry): is the challenge's type `Curve` inhabited?
The projective line over a finite field, using three facts about `PSpace` from the solution
library (smoothness, geometric irreducibility, dimension).  The challenge's `Curve` is the one
imported from `ComparatorChallenges.FunctionFieldBSD`. -/

set_option autoImplicit false

open CategoryTheory Limits AlgebraicGeometry OAI.NumberTheory.Transcendence
open OAI.ArithmeticGeometry.FunctionField

noncomputable section

/-- the projective line over a finite field `k`, as an inhabitant of the challenge's `Curve` -/
def auditP1 (k : Type) [Field k] [Finite k] : Curve where
  k := k
  X := Spec (.of k) ⨯ PSpace (Fin 2)
  π := prod.fst
  smooth := inferInstanceAs (Smooth (prod.fst : Spec (.of k) ⨯ PSpace (Fin 2) ⟶ Spec (.of k)))
  projective := by
    refine ⟨Fin 2, inferInstance,
      (prod.snd : Spec (.of k) ⨯ PSpace (Fin 2) ⟶ PSpace (Fin 2)), ?_⟩
    have e : prod.lift (prod.fst : Spec (.of k) ⨯ PSpace (Fin 2) ⟶ Spec (.of k)) prod.snd =
        𝟙 _ := by
      ext <;> simp
    change IsClosedImmersion
      (prod.lift (prod.fst : Spec (.of k) ⨯ PSpace (Fin 2) ⟶ Spec (.of k)) prod.snd)
    rw [e]
    infer_instance
  connected := by
    have hirr : GeometricallyIrreducible
        (prod.fst : Spec (.of k) ⨯ PSpace (Fin 2) ⟶ Spec (.of k)) := inferInstance
    refine ⟨fun K _ y Z fst snd hpb => ?_⟩
    have : IrreducibleSpace Z := hirr.geometrically_irreducibleSpace y fst snd hpb
    infer_instance
  dim := by
    have h := AlgebraicGeometry.PSpace.dim k (Fin 2)
    rw [AlgebraicGeometry.Scheme.topologicalKrullDim_eq] at h
    rw [h]
    simp

#print axioms auditP1

instance : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩

theorem audit_curve_nonempty : Nonempty Curve := ⟨auditP1 (ZMod 2)⟩

#print axioms audit_curve_nonempty

end
