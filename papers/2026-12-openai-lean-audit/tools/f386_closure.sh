#!/bin/sh
# Runs INSIDE the sandbox.  Kernel-term closure of chosen root constants.
# Usage: f386_closure.sh <name> <comma-separated root modules> <comma-separated root constants>
# Writes /work/extract/<name>.jsonl and /work/extract/<name>.log
set -eu
name=$1; mods=$2; consts=$3
mkdir -p /work/extract
f=/work/extract/Closure_$name.lean
{ echo "import Lean"; for m in $(echo "$mods" | tr ',' ' '); do echo "import $m"; done; cat /tools/F386ClosureBody.lean; } > "$f"
cd /work/extract
if T2_ROOTS="$consts" T2_OUT="/work/extract/$name.jsonl" LEAN_PATH="/work/lib:$LEAN_PATH_BASE" \
  /toolchain/bin/lean -j4 "$f" > "/work/extract/$name.log" 2>&1; then echo "closure $name OK"; else echo "closure $name FAILED"; tail -20 "/work/extract/$name.log"; exit 1; fi
tail -3 "/work/extract/$name.log"
