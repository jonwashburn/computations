/- The two results OpenAI's scope note states without a short statement file, printed with the definitions they rest on. -/
import OAI.NumberTheory.EllipticRank
import OAI.NumberTheory.ShaAV
set_option pp.fieldNotation false

/-- The p-primary Selmer corank equals the Mordell-Weil rank, over any number field K and for every prime p (one clause of `SAV.cor10`). -/
theorem audit_selmer_corank (K : Type) [Field K] [NumberField K] (A : SAV.AbVar K) (p : ℕ) [Fact p.Prime] :
    SAV.Selmer.corank p (A.SelInf K p) = Module.rank ℤ (A.Point K) := by
  have h := SAV.cor10 K A K p
  obtain ⟨-, -, ⟨κ, hκ, -⟩, ⟨ρ, hρ, -⟩, h⟩ := h
  exact (h κ ρ hκ hρ).2.2.2.1

#print axioms audit_selmer_corank
#print axioms SAV.cor10
#check @SAV.cor10
#print SAV.Corollary1_10
#print SAV.Selmer.corank
#print SAV.AbVar.SelInf
#print SAV.AbVar.Sel
#print SAV.AbVar.IsKummer
#print SAV.AbVar.Hn
#print SAV.AbVar.Zn
#print SAV.AbVar.Bn
#print SAV.AbVar.Point
#print OAI.NumberTheory.RankCircuits.HW.localFactor
#print WeierstrassCurve.localPolynomial
#print WeierstrassCurve.LFunction
#print WeierstrassCurve.LSeries
