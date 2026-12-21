import ComparatorChallenges.TateDivisorsSurface

/-!
Audit part tate_surface, file Pin2: the inverse image data (`star`, `constant`), the coefficient maps
`coeff` and the unit sheaf are determined by the stated fields.
-/

attribute [-instance] CategoryTheory.catToReflQuiver

open CategoryTheory Limits Opposite AlgebraicGeometry
open OAI.ArithmeticGeometry.FunctionField

namespace Audit

/-- `star` is determined up to canonical isomorphism: it is a left adjoint of the pushforward. -/
noncomputable def invImage_star_unique {X Y : Scheme.{0}} {f : X ⟶ Y} (p p' : InverseImage f) :
    p.star ≅ p'.star :=
  p.adj.leftAdjointUniq p'.adj

/-- A monomorphism of etale sheaves is injective on sections. -/
theorem sheaf_mono_app_injective {X : Scheme.{0}} {A B : EtSh X} (φ : A ⟶ B) [Mono φ]
    (U : X.Etale) : Function.Injective (φ.hom.app (op U)) := by
  haveI h1 : Mono φ.hom := (sheafToPresheaf _ _).map_mono φ
  have h2 : Mono (φ.hom.app (op U)) := inferInstance
  exact (AddCommGrpCat.mono_iff_injective _).mp h2

/-- `constant M` is determined by `canonical`: a morphism `star (Const M) ⟶ Const M` whose adjunct
sends generators to generators is the given one. So a sign change or any other automorphism of the
constant sheaf cannot be inserted. -/
theorem invImage_constant_unique {X Y : Scheme.{0}} {f : X ⟶ Y} (p : InverseImage f)
    (M : AddCommGrpCat.{1}) (c : p.star.obj ((Const Y).obj M) ⟶ (Const X).obj M)
    (hc : ∀ U : Y.Etale, generator M U ≫ (p.adj.homEquiv _ _ c).hom.app (op U)
        = generator M ((baseChange f).obj U)) :
    c = (p.constant M).hom := by
  apply (p.adj.homEquiv _ _).injective
  apply Sheaf.hom_ext
  refine sheafify_hom_ext _ _ _ (ObjectProperty.FullSubcategory.property _) ?_
  apply NatTrans.ext
  funext U
  rcases U with ⟨U⟩
  exact (hc U).trans (p.canonical M U).symm

section

variable {ℓ : ℕ} [Fact ℓ.Prime] {P : Picard}

/-- `coeff f n` is determined by `Kummer.canonical`. In particular it cannot be chosen to be zero
unless the canonical pullback of units is trivial on the sections of `F Y n`. -/
theorem kummer_coeff_unique (T : Kummer P ℓ) {X Y : Scheme.{0}} (f : X ⟶ Y) (n : ℕ)
    (a : (T.invImage f).star.obj (T.F Y n) ⟶ T.F X n)
    (ha : ∀ (U : Y.Etale) (s : (T.F Y n).obj.obj (op U)),
      ((T.g X).sections _ ((T.incl X n).hom.app _ ((T.invImage f).onSections a U s))).toMul =
        unitMap (pullback.fst U.hom f) ((T.g Y).sections U ((T.incl Y n).hom.app _ s)).toMul) :
    a = T.coeff f n := by
  haveI := T.mono X n
  apply ((T.invImage f).adj.homEquiv _ _).injective
  apply Sheaf.hom_ext
  apply NatTrans.ext
  funext U
  rcases U with ⟨U⟩
  apply ConcreteCategory.hom_ext
  intro s
  apply sheaf_mono_app_injective (T.incl X n)
  apply ((T.g X).sections _).injective
  apply Additive.toMul.injective
  exact (ha U s).trans (T.canonical f n U s).symm

/-- The attack "choose every `coeff` to be zero" (which would make every pullback zero and both sides
of the challenge statement `{0}`) is excluded by `Kummer.canonical`: if `coeff f n = 0`, then every
section of `F Y n` over every etale `U` over `Y` pulls back to the trivial unit on `U ×_Y X`. -/
theorem kummer_coeff_zero_imp (T : Kummer P ℓ) {X Y : Scheme.{0}} (f : X ⟶ Y) (n : ℕ)
    (h0 : T.coeff f n = 0) (U : Y.Etale) (s : (T.F Y n).obj.obj (op U)) :
    unitMap (pullback.fst U.hom f) ((T.g Y).sections U ((T.incl Y n).hom.app _ s)).toMul = 1 := by
  rw [← T.canonical f n U s]
  haveI := (T.invImage f).continuous
  haveI hG : ((baseChange f).sheafPushforwardContinuous AddCommGrpCat.{1}
      Y.smallEtaleTopology X.smallEtaleTopology).Additive :=
    (T.invImage f).adj.right_adjoint_additive
  have h1 : (T.invImage f).adj.homEquiv _ _ (T.coeff f n) = 0 := by
    rw [h0, Adjunction.homEquiv_unit, Functor.map_zero, comp_zero]
  have h2 : (T.invImage f).onSections (T.coeff f n) U s = 0 := by
    show ((T.invImage f).adj.homEquiv _ _ (T.coeff f n)).hom.app (op U) s = 0
    rw [h1]
    first | rfl | simp
  rw [h2, map_zero, map_zero]
  first | rfl | simp

end

/-- Two unit sheaves on `X` have the same sections, naturally: the sheaf of `Gm X` is determined. -/
noncomputable def gmSectionsIso {X : Scheme.{0}} (g g' : Gm X) (U : X.Etale) :
    g.sheaf.obj.obj (op U) ≃+ g'.sheaf.obj.obj (op U) :=
  (g.sections U).trans (g'.sections U).symm

theorem gmSectionsIso_natural {X : Scheme.{0}} (g g' : Gm X) {U V : X.Etale} (f : U ⟶ V)
    (s : g.sheaf.obj.obj (op V)) :
    gmSectionsIso g g' U (g.sheaf.obj.map f.op s) =
      g'.sheaf.obj.map f.op (gmSectionsIso g g' V s) := by
  apply (g'.sections U).injective
  apply Additive.toMul.injective
  rw [g'.res]
  simp only [gmSectionsIso, AddEquiv.trans_apply, AddEquiv.apply_symm_apply]
  exact g.res f s

end Audit

#print axioms Audit.invImage_star_unique
#print axioms Audit.sheaf_mono_app_injective
#print axioms Audit.invImage_constant_unique
#print axioms Audit.kummer_coeff_unique
#print axioms Audit.kummer_coeff_zero_imp
#print axioms Audit.gmSectionsIso_natural
