#!/bin/sh
# Runs INSIDE the sandbox, after f386_decoys.sh: the replay tools on the honest control and on the planted kernel bypass.
# Each tool must report OK for Decoy.SolutionGood and FAIL for Decoy.SolutionSkipKernel.
D=/work/decoys; export LEAN_PATH="$D/lib:$LEAN_PATH_BASE"; L=/toolchain/bin/lean
printf 'Decoy.SolutionGood\nDecoy.SolutionSkipKernel\n' > $D/permodule.mods
rm -f $D/permodule.out $D/permodule_count.out
$L --run /tools/F386Replay.lean $D/permodule.mods $D/permodule.out; echo "F386Replay (one module at a time): exit=$?"; cat $D/permodule.out
$L --run /tools/F386ReplayCount.lean $D/permodule.mods $D/permodule_count.out; echo "F386ReplayCount (the same, with a counter): exit=$?"; cat $D/permodule_count.out
