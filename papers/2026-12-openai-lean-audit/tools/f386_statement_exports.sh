#!/bin/sh
# Runs INSIDE the sandbox: export each short statement file's theorem (its proof is the placeholder) with everything it depends on.
P=OAI.ArithmeticGeometry.FunctionField.Comparator; C=ComparatorChallenges
/tools/f386_export.sh st_ShaFiniteness $C.ShaFiniteness WeierstrassCurve.Affine.Rat.finite_tateShafarevich &
/tools/f386_export.sh st_ShaAV $C.ShaAV SAV.AbVar.finite_tateShafarevich &
/tools/f386_export.sh st_FunctionFieldBSD $C.FunctionFieldBSD $P.birch_swinnerton_dyer &
/tools/f386_export.sh st_TateDivisorsSurface $C.TateDivisorsSurface $P.tate_divisors_surface $P.tate_divisors_surface_integral &
/tools/f386_export.sh st_BSD $C.BSD WeierstrassCurve.Affine.Rat.weakBSD &
wait
