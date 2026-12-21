#!/bin/sh
# Runs INSIDE the sandbox.  Literal `#print axioms` and `#check` for named theorems of one module.
# Usage: f386_axioms.sh <name> <module> <comma-separated theorem names> [libdir]
# Writes /work/extract/axioms_<name>.lean and /work/extract/axioms_<name>.log
set -eu
name=$1; mod=$2; thms=$3; lib=${4:-/work/lib}
mkdir -p /work/extract
f=/work/extract/axioms_$name.lean
{ echo "import $mod"; for t in $(echo "$thms" | tr ',' ' '); do echo "#check @$t"; echo "#print axioms $t"; done; } > "$f"
cd /work/extract
LEAN_PATH="$lib:$LEAN_PATH_BASE" /toolchain/bin/lean -j4 "$f" > "/work/extract/axioms_$name.log" 2>&1 || echo "lean exit $?" >> "/work/extract/axioms_$name.log"
cat "/work/extract/axioms_$name.log"
