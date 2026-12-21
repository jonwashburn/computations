#!/bin/sh
# Runs INSIDE the sandbox.  Statement match between a challenge module and a solution module.
# Usage: f386_match.sh <name> <challenge module> <solution module> <comma-separated theorem names> [libdir]
# Writes /work/extract/match_<name>.jsonl and /work/extract/match_<name>.log ; exit code 0 iff no mismatch.
set -u
name=$1; chal=$2; sol=$3; thms=$4; lib=${5:-/work/lib}
mkdir -p /work/extract
cd /work/extract
LEAN_PATH="$lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386StatementMatch.lean "$chal" "$sol" "$thms" "/work/extract/match_$name.jsonl" > "/work/extract/match_$name.log" 2>&1
code=$?
echo "exit=$code" >> "/work/extract/match_$name.log"
tail -60 "/work/extract/match_$name.log"
exit $code
