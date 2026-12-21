import ComparatorChallenges.TateDivisorsSurface

/-!
Audit part tate_surface, file Facts: small facts about the conventions of the challenge file, as named
theorems with their axioms. This file keeps every Mathlib instance active (it does NOT repeat the
challenge file's `attribute [-instance]` lines).
-/

open CategoryTheory Limits Opposite AlgebraicGeometry
open OAI.ArithmeticGeometry.FunctionField

namespace Audit

/-- The order used by `Order.krullDim X`: `x ≤ y` means `y` specializes to `x`. -/
theorem order_direction (X : Scheme.{0}) (x y : X) : (x ≤ y) = (y ⤳ x) := rfl

/-- `geometric k Ω` is the inverse of the `#k`-power map. -/
theorem geometric_symm_apply (k Ω : Type) [Field k] [Finite k] [Field Ω] [Algebra k Ω]
    [IsAlgClosure k Ω] (x : Ω) : (geometric k Ω).symm x = x ^ Nat.card k := by
  letI := Fintype.ofFinite k
  simp [geometric, Nat.card_eq_fintype_card]

/-- The removed instance `catToReflQuiver` gives a Quiver structure on `Scheme` that is definitionally
the one of the category structure. -/
theorem quiver_instances_defeq :
    @ReflQuiver.toQuiver Scheme.{0} (CategoryTheory.catToReflQuiver) =
      (inferInstance : CategoryStruct Scheme.{0}).toQuiver := rfl

/-- The empty scheme satisfies the dimension hypothesis. -/
theorem krullDim_empty (X : Scheme.{0}) [IsEmpty X] : Order.krullDim X ≤ 2 := by
  rw [Order.krullDim_eq_bot]; exact bot_le

/-- The direction of the specialization order is irrelevant for the dimension. -/
theorem krullDim_orderDual_eq (X : Scheme.{0}) : Order.krullDim Xᵒᵈ = Order.krullDim X :=
  Order.krullDim_orderDual

/-- Fixed points of a bijection and of its inverse coincide (direction of Frobenius). -/
theorem fixed_points_inverse {M : Type*} (a b : M → M) (hab : ∀ x, a (b x) = x)
    (hba : ∀ x, b (a x) = x) : {x | a x = x} = {x | b x = x} := by
  ext x
  constructor
  · intro h; show b x = x; have := hba x; rw [h] at this; exact this
  · intro h; show a x = x; have := hab x; rw [h] at this; exact this

/-- The rational statement, restated in this file where all Mathlib instances are active. -/
def RestatedQ : Prop :=
  ∃ P : Picard, ∀ (ℓ : ℕ) [Fact ℓ.Prime], ∃ T : Kummer P ℓ,
    ∀ (k : Type) [Field k] [Finite k]
      (X : Scheme.{0}) (f : X ⟶ Spec (.of k)) [Smooth f],
    OAI.ArithmeticGeometry.FunctionField.Projective f → Order.krullDim X ≤ 2 →
    ∀ (Ω : Type) [Field Ω] [Algebra k Ω] [IsAlgClosure k Ω] (h : (ℓ : k) ≠ 0),
    Set.range (cycleQ f Ω T h) =
      {x | T.pullQ (galMap f (geometric k Ω)) x = x}

/-- The integral statement, restated the same way. -/
def RestatedZ : Prop :=
  ∃ P : Picard, ∀ (ℓ : ℕ) [Fact ℓ.Prime], ∃ T : Kummer P ℓ,
    ∀ (k : Type) [Field k] [Finite k]
      (X : Scheme.{0}) (f : X ⟶ Spec (.of k)) [Smooth f],
    OAI.ArithmeticGeometry.FunctionField.Projective f → Order.krullDim X ≤ 2 →
    ∀ (Ω : Type) [Field Ω] [Algebra k Ω] [IsAlgClosure k Ω] (h : (ℓ : k) ≠ 0),
    Set.range (cycleZ f Ω T h) =
      {x | T.pullZ (galMap f (geometric k Ω)) x = x}

/-- The restated propositions are definitionally the types of the challenge theorems. -/
theorem restatedQ_eq : RestatedQ = type_of% @Comparator.tate_divisors_surface := rfl

theorem restatedZ_eq : RestatedZ = type_of% @Comparator.tate_divisors_surface_integral := rfl

/-- The Krull dimension of the specialization order on a scheme is the topological Krull dimension
(supremum of lengths of chains of irreducible closed subsets). -/
theorem krullDim_eq_topological (X : Scheme.{0}) : topologicalKrullDim X = Order.krullDim X := by
  letI : PartialOrder X := specializationOrder X
  exact Order.krullDim_eq_of_orderIso irreducibleSetEquivPoints

end Audit

#print axioms Audit.order_direction
#print axioms Audit.geometric_symm_apply
#print axioms Audit.quiver_instances_defeq
#print axioms Audit.krullDim_empty
#print axioms Audit.krullDim_orderDual_eq
#print axioms Audit.fixed_points_inverse
#print axioms Audit.restatedQ_eq
#print axioms Audit.restatedZ_eq
#print axioms Audit.krullDim_eq_topological
