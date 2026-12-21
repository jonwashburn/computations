#!/bin/sh
# Runs INSIDE the sandbox after the build.  For each endpoint: literal axiom printout, statement
# match against the challenge, kernel-term closure.  Usage: f386_post.sh [endpoint ...]
set -u
P=OAI.ArithmeticGeometry.FunctionField.Comparator
run() {
  name=$1; chal=$2; sol=$3; thms=$4
  echo "######## $name"
  /usr/bin/time -f "axioms $name: %es %MkB" /tools/f386_axioms.sh "$name" "$sol" "$thms"
  /usr/bin/time -f "match $name: %es %MkB" /tools/f386_match.sh "$name" "$chal" "$sol" "$thms" | grep -E '"(mismatches|identical|statement_closure_constants|challenge_defined_constants_entered|library_constants_reached|differ_in_binder_names_or_annotations_only)"|problems|exit=|MISMATCH|DIFFERS|MISSING'
  /usr/bin/time -f "closure $name: %es %MkB" /tools/f386_closure.sh "$name" "$sol" "$thms"
}
want=" ${*:-BSD ShaFiniteness ShaAV TateDivisorsSurface FunctionFieldBSD} "
case "$want" in *" BSD "*) run BSD ComparatorChallenges.BSD OAI.NumberTheory.BSD.WeakBSD WeierstrassCurve.Affine.Rat.weakBSD;; esac
case "$want" in *" ShaFiniteness "*) run ShaFiniteness ComparatorChallenges.ShaFiniteness OAI.NumberTheory.ShaFiniteness.Comparator WeierstrassCurve.Affine.Rat.finite_tateShafarevich;; esac
case "$want" in *" ShaAV "*) run ShaAV ComparatorChallenges.ShaAV OAI.NumberTheory.ShaAV.Comparator SAV.AbVar.finite_tateShafarevich;; esac
case "$want" in *" TateDivisorsSurface "*) run TateDivisorsSurface ComparatorChallenges.TateDivisorsSurface OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator $P.tate_divisors_surface,$P.tate_divisors_surface_integral;; esac
case "$want" in *" FunctionFieldBSD "*) run FunctionFieldBSD ComparatorChallenges.FunctionFieldBSD OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator $P.birch_swinnerton_dyer;; esac
case "$want" in *" ERH "*) run ERH ComparatorChallenges.ExtendedRiemannHypothesis OAI.NumberTheory.ExtendedRiemannHypothesis.FormalConjectures OAI.NumberTheory.ExtendedRiemannHypothesis.riemannHypothesis,OAI.NumberTheory.GRH.generalized_riemann_hypothesis,OAI.NumberTheory.ERH.extended_riemann_hypothesis;; esac
case "$want" in *" ClassicalABC "*) run ClassicalABC ComparatorChallenges.ClassicalABC OAI.NumberTheory.ABC.Main OAI.NumberTheory.ABC.abc,OAI.NumberTheory.ABC.abc.variants.lt_constant_mul,OAI.NumberTheory.ABC.abc.variants.quality;; esac
echo "######## done"
