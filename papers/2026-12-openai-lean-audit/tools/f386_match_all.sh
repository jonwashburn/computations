#!/bin/sh
# Runs INSIDE the sandbox: the statement comparison for the five statement files, side by side.
P=OAI.ArithmeticGeometry.FunctionField.Comparator; D=/work/extract/match_all; mkdir -p $D
go() { LEAN_PATH="/work/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386StatementMatch.lean "$2" "$3" "$4" "$D/match_$1.jsonl" > "$D/match_$1.log" 2>&1 & }
go BSD ComparatorChallenges.BSD OAI.NumberTheory.BSD.WeakBSD WeierstrassCurve.Affine.Rat.weakBSD
go ShaFiniteness ComparatorChallenges.ShaFiniteness OAI.NumberTheory.ShaFiniteness.Comparator WeierstrassCurve.Affine.Rat.finite_tateShafarevich
go ShaAV ComparatorChallenges.ShaAV OAI.NumberTheory.ShaAV.Comparator SAV.AbVar.finite_tateShafarevich
go TateDivisorsSurface ComparatorChallenges.TateDivisorsSurface OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator $P.tate_divisors_surface,$P.tate_divisors_surface_integral
go FunctionFieldBSD ComparatorChallenges.FunctionFieldBSD OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator $P.birch_swinnerton_dyer
wait
