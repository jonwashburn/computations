import ComparatorChallenges.FunctionFieldBSD
open OAI.ArithmeticGeometry.FunctionField
open CategoryTheory Limits Opposite AlgebraicGeometry MonoidalCategory MonObj
open scoped OAI.ArithmeticGeometry.FunctionField.Curve.Place

/-!
Audit part ffbsd_lfunction, second file of machine-checked pinning facts:
`LieBundle` (sections over affine opens and their restriction maps are determined),
`Represented` (the presheaf is determined), `Restrictions` (the restriction map is determined),
and a dump of the closed instance arguments used in the last clause of the challenge theorem.
-/

noncomputable section
namespace Audit386

/-! ## H. `LieBundle`: the restriction of the Lie sheaf to affine opens is determined -/

section Lie
variable {X : Scheme.{0}} {G : Over X} [GrpObj G] [IsCommMonObj G] (L1 L2 : LieBundle G)

/-- Over an affine open, the sections of two Lie bundles correspond bijectively,
compatibly with the maps `tangent` to dual-number points. -/
theorem lie_sections_pinned {U : X.Opens} (h : IsAffineOpen U) (s1 : L1.sheaf.obj.obj (op U)) :
    ∃! s2 : L2.sheaf.obj.obj (op U), L2.tangent h s2 = L1.tangent h s1 := by
  have hm : Additive.ofMul (Additive.toMul (L1.tangent h s1)) ∈ Set.range (L2.tangent h) :=
    (L2.image h _).mpr ((L1.image h _).mp ⟨s1, rfl⟩)
  obtain ⟨s2, hs2⟩ := hm
  exact ⟨s2, hs2, fun y hy => L2.inj h (hy.trans hs2.symm)⟩

/-- The correspondence is additive. -/
theorem lie_sections_additive {U : X.Opens} (h : IsAffineOpen U)
    (s1 t1 : L1.sheaf.obj.obj (op U)) (s2 t2 : L2.sheaf.obj.obj (op U))
    (hs : L2.tangent h s2 = L1.tangent h s1) (ht : L2.tangent h t2 = L1.tangent h t1) :
    L2.tangent h (s2 + t2) = L1.tangent h (s1 + t1) := by
  rw [map_add, map_add, hs, ht]

/-- The correspondence commutes with restriction between affine opens. -/
theorem lie_restriction_pinned {U V : X.Opens} (hU : IsAffineOpen U) (hV : IsAffineOpen V)
    (i : U ⟶ V) (s1 : L1.sheaf.obj.obj (op V)) (s2 : L2.sheaf.obj.obj (op V))
    (hs : L2.tangent hV s2 = L1.tangent hV s1) :
    L2.tangent hU (L2.sheaf.obj.map i.op s2) = L1.tangent hU (L1.sheaf.obj.map i.op s1) := by
  obtain ⟨f1, hf1, r1⟩ := L1.restriction hU hV i
  obtain ⟨f2, hf2, r2⟩ := L2.restriction hU hV i
  have hf : f2 = f1 := by
    apply RingHom.ext
    intro a
    apply TrivSqZeroExt.ext
    · rw [(hf2 a).1, (hf1 a).1]
    · rw [(hf2 a).2, (hf1 a).2]
  apply Additive.toMul.injective
  apply Over.OverMorphism.ext
  rw [r2 s2, r1 s1, hf, hs]

/-- A section over an affine open that maps to the zero tangent vector is zero:
the zero sheaf is not a Lie bundle unless every tangent vector along the unit section is trivial. -/
theorem lie_no_collapse {U : X.Opens} (h : IsAffineOpen U) (p : thick h ⟶ G)
    (hp : thin _ ≫ p.left = h.fromSpec ≫ η[G].left) :
    ∃ s : L1.sheaf.obj.obj (op U), L1.tangent h s = Additive.ofMul p :=
  (L1.image h p).mpr hp

end Lie

/-! ## I. `Represented`: the underlying presheaf is determined -/

section Rep
variable {B : Curve} [B.Generic] (A : AV B.K) {S : Scheme.{0}} (i : S ⟶ Spec (.of B.K))
  (R1 R2 : Represented A i)

theorem represented_natural {U V : S.Etale} (f : U ⟶ V) (s : R1.sheaf.obj.obj (op V)) :
    (R2.sections U).symm (R1.sections U (R1.sheaf.obj.map f.op s)) =
      R2.sheaf.obj.map f.op ((R2.sections V).symm (R1.sections V s)) := by
  apply (R2.sections U).injective
  rw [AddEquiv.apply_symm_apply]
  apply Additive.toMul.injective
  apply Over.OverMorphism.ext
  rw [R1.res f s, R2.res f _, AddEquiv.apply_symm_apply]

end Rep

/-! ## J. `Restrictions`: the restriction map is the pullback determined by the other fields -/

theorem restriction_eq {B : Curve} [B.Generic] [B.Completions] (A : AV B.K) (R : Restrictions A)
    (v : B.Place) :
    ⇑(R.restriction v) = fun x => (R.inverseImage v).pull (R.coeff v) 1 x :=
  funext (R.pull v)

theorem mem_sha_iff {B : Curve} [B.Generic] [B.Completions] (A : AV B.K) (R : Restrictions A)
    (x : H R.globalA.sheaf 1) :
    x ∈ Sha A R ↔ ∀ v : B.Place, (R.inverseImage v).pull (R.coeff v) 1 x = 0 := by
  simp only [Sha, AddSubgroup.mem_iInf, AddMonoidHom.mem_ker, R.pull]

end Audit386

#print axioms Audit386.lie_sections_pinned
#print axioms Audit386.lie_sections_additive
#print axioms Audit386.lie_restriction_pinned
#print axioms Audit386.lie_no_collapse
#print axioms Audit386.represented_natural
#print axioms Audit386.restriction_eq
#print axioms Audit386.mem_sha_iff

/-! ## K. closed instance arguments in the challenge theorem and in `Continuation` -/

open Lean Meta Elab Command in
run_cmd do
  let env ← getEnv
  let targets : List (Name × List Name) :=
    [(`OAI.ArithmeticGeometry.FunctionField.Comparator.birch_swinnerton_dyer,
        [`meromorphicOrderAt, `Meromorphic, `Filter.Tendsto, `nhdsWithin, `nhds, `Module.Finite,
         `Module.finrank, `HDiv.hDiv, `HPow.hPow, `Complex.ofReal, `Nat.cast, `Finite, `ExistsUnique]),
     (`OAI.ArithmeticGeometry.FunctionField.Curve.Place.LocalPolynomial.determinant,
        [`LinearMap.det, `LinearMap.restrict, `HSMul.hSMul, `Polynomial.eval, `Polynomial.map, `algebraMap]),
     (`OAI.ArithmeticGeometry.FunctionField.Continuation, [`HasProd]),
     (`OAI.ArithmeticGeometry.FunctionField.formula, [`finprod, `HPow.hPow, `Nat.card])]
  let mut out := ""
  for (c, heads) in targets do
    let some ci := env.find? c | throwError "missing {c}"
    let body := match ci.value? with
      | some v => mkApp2 (mkConst `And) ci.type v   -- search both type and value
      | none => ci.type
    for hd in heads do
      match body.find? (fun e => e.isAppOf hd) with
      | none => out := out ++ s!"{c}: {hd} not found\n"
      | some e =>
        let mut k := 0
        for a in e.getAppArgs do
          if !a.hasLooseBVars then
            let s ← liftTermElabM <| withOptions (fun o => o.setBool `pp.explicit true) <| do
              return toString (← ppExpr a)
            out := out ++ s!"{c} / {hd} / closed arg {k}: {s}\n"
          k := k + 1
  logInfo m!"{out}"
