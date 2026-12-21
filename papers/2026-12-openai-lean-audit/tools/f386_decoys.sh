#!/bin/sh
# Runs INSIDE the sandbox.  Compiles the planted-fault controls and runs every check on them.
# Usage: f386_decoys.sh      (sources in /tools/decoys, output in /work/decoys)
set -u
D=/work/decoys; L=$D/lib
rm -rf "$D"; mkdir -p "$L/Decoy" "$D/out"
cd /tools/decoys
for m in Challenge SolutionGood SolutionChangedDef SolutionAxiom SolutionSorry SolutionNative SolutionSkipKernel; do
  LEAN_PATH="$L:$LEAN_PATH_BASE" /toolchain/bin/lean -j2 -o "$L/Decoy/$m.olean" -i "$L/Decoy/$m.ilean" "Decoy/$m.lean" > "$D/out/compile_$m.log" 2>&1
  echo "compile Decoy.$m exit=$?"
done
cd "$D/out"
for m in SolutionGood SolutionChangedDef SolutionAxiom SolutionSorry SolutionNative SolutionSkipKernel; do
  echo "=== $m"
  { echo "import Decoy.$m"; echo "#print axioms Decoy.goal"; } > "ax_$m.lean"
  LEAN_PATH="$L:$LEAN_PATH_BASE" /toolchain/bin/lean "ax_$m.lean" 2>&1 | tr '\n' ' '; echo
  LEAN_PATH="$L:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386StatementMatch.lean Decoy.Challenge "Decoy.$m" Decoy.goal "$D/out/match_$m.jsonl" > "match_$m.log" 2>&1
  echo "statement match exit=$? problems: $(grep -A6 '"problems"' "match_$m.log" | tr -d '\n' | cut -c1-260)"
  LEAN_PATH="$L:$LEAN_PATH_BASE" /toolchain/bin/leanchecker "Decoy.$m" > "replay_$m.log" 2>&1
  echo "kernel replay exit=$? $(head -c 300 "replay_$m.log" | tr '\n' ' ')"
done
