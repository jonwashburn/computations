#!/bin/sh
# Runs INSIDE the sandbox.
LEAN_PATH="/work/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386DupCompare.lean /work/replay_modules.txt /work/census/dup_compare.txt; echo exit=$?
