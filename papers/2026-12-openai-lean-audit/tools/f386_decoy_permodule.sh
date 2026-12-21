#!/bin/sh
# Runs INSIDE the sandbox: the per-module replay tool on the honest control and on the planted kernel bypass.
rm -f /work/decoys/permodule.out
LEAN_PATH="/work/decoys/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386Replay.lean /work/decoys/permodule.mods /work/decoys/permodule.out
echo "exit=$?"; cat /work/decoys/permodule.out
