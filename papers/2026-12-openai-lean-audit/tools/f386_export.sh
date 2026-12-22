#!/bin/sh
# Runs INSIDE the sandbox: write the full dependency closure of one endpoint's theorems, Mathlib and Lean's core included,
# in the text format external checkers read (lean4export v4.34.0, built with Lean 4.34.1).
# Usage: f386_export.sh <label> <solution module> <theorem> [<theorem> ...]      output /work/second/<label>.ndjson
D=/work/second; l=$1; m=$2; shift 2; ulimit -s unlimited 2>/dev/null || ulimit -s "$(ulimit -H -s)"
LEAN_PATH="${EXTRA:-}/work/lib:$LEAN_PATH_BASE" LEAN_STACK_SIZE_KB=8388608 $D/bin/lean4export "$m" -- "$@" > "$D/$l.ndjson" 2> "$D/$l.export.err"
echo "export $l exit=$? bytes=$(stat -c %s "$D/$l.ndjson") lines=$(wc -l < "$D/$l.ndjson") sha256=$(sha256sum "$D/$l.ndjson" | cut -d' ' -f1)" | tee "$D/$l.export.txt"
