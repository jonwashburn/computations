#!/bin/sh
# Runs INSIDE the sandbox: export the closures of the six theorems, one file per solution module, and of the Selmer corank theorem.
P=OAI.ArithmeticGeometry.FunctionField.Comparator
/tools/f386_export.sh ShaFiniteness OAI.NumberTheory.ShaFiniteness.Comparator WeierstrassCurve.Affine.Rat.finite_tateShafarevich &
/tools/f386_export.sh ShaAV OAI.NumberTheory.ShaAV.Comparator SAV.AbVar.finite_tateShafarevich &
/tools/f386_export.sh FunctionField OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator $P.birch_swinnerton_dyer $P.tate_divisors_surface $P.tate_divisors_surface_integral &
/tools/f386_export.sh Selmer OAI.NumberTheory.ShaAV SAV.cor10 &
/tools/f386_export.sh BSD OAI.NumberTheory.BSD.WeakBSD WeierstrassCurve.Affine.Rat.weakBSD &
wait
