#!/bin/sh
# Runs INSIDE the sandbox.  Small changes planted in a copy of the real function-field statement file
# (872 declarations in its statement closure); each copy is compared with OpenAI's solution, as the real file was.
set -u
D=/work/decoys_large; L=$D/lib; S=$D/src/DecoyLarge; SRC=/src/ComparatorChallenges/FunctionFieldBSD.lean
SOL=OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator; T=OAI.ArithmeticGeometry.FunctionField.Comparator.birch_swinnerton_dyer
mkdir -p "$S" "$L/DecoyLarge" "$D/out"
# name, line as it stands (must occur exactly once), line as planted ("-" deletes it)
one() {
  n=$1; old=$(sha256sum "$S/$n.lean" 2>/dev/null); cp "$SRC" "$S/$n.lean"
  if [ $# -gt 1 ]; then
    python3 -I - "$S/$n.lean" "$2" "$3" <<'P' || { echo "$n: edit failed"; return; }
import sys
p, a, b = sys.argv[1:]; s = open(p, encoding="utf-8").read(); assert s.count(a) == 1, (s.count(a), a)
open(p, "w", encoding="utf-8").write(s.replace(a, "" if b == "-" else b))
P
  fi
  c=0; new=$(sha256sum "$S/$n.lean"); cd "$D/src"
  # a copy that is already compiled from the same source is reused
  if [ "$old" != "$new" ] || [ ! -f "$L/DecoyLarge/$n.olean" ]; then LEAN_PATH="$L:$LEAN_PATH_BASE" /toolchain/bin/lean -j2 $OPTS -o "$L/DecoyLarge/$n.olean" -i "$L/DecoyLarge/$n.ilean" "DecoyLarge/$n.lean" > "$D/out/compile_$n.log" 2>&1; c=$?; fi
  LEAN_PATH="$L:/work/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386StatementMatch.lean "DecoyLarge.$n" $SOL $T "$D/out/match_$n.jsonl" > "$D/out/match_$n.log" 2>&1
  { echo "=== $n   planted: ${2:-nothing (control)}   ->   ${3:-}"; echo "compile exit=$c"; python3 -I - "$D/out/match_$n.log" <<'P'
import json, re, sys
s = open(sys.argv[1]).read(); m = re.search(r'"mismatches": (\d+)', s); print("mismatches", m.group(1) if m else "NO RESULT: " + s[-300:])
for l in re.findall(r'"((?:MISMATCH|MISSING|ROOT|LIBRARY)[^"]*)"', s)[:6]: print("  ", l[:230])
P
  } > "$D/out/report_$n.txt" 2>&1
}
OPTS=${OPTS:-}
one Control &
one FieldWeakened "dim : Order.krullDim X = 1" "dim : Order.krullDim X ≤ 1" &
one FieldDropped "  high (i : ℕ) : 1 < i → dim i = 0
" "-" &
one LimitChanged "Tendsto (fun n => m.height d (s n) / (n : ℝ)^2)" "Tendsto (fun n => m.height d (s n) / (n : ℝ))" &
one InstanceChanged "  [finite : Finite k]" "  [finite : Nonempty k]" &
one ExponentSign "(B.q : ℝ) ^ V.χ *" "(B.q : ℝ) ^ (-V.χ) *" &
one ClauseDropped "            c ≠ 0 ∧ Tendsto" "            Tendsto" &
wait
cat "$D"/out/report_Control.txt; for f in "$D"/out/report_[!C]*.txt "$D"/out/report_Clause*.txt; do cat "$f"; done
