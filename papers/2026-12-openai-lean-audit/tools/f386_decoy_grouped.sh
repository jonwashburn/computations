#!/bin/sh
# Runs INSIDE the sandbox, after f386_decoy_permodule.sh: the grouped replay on the same two modules, in groups of one and of two.
# The group that holds the planted kernel bypass must FAIL.
D=/work/decoys; C=$D/group_cfg.json
printf '{"trees":[{"prefixes":["Decoy"],"src_root":"/tools/decoys","options":[]}]}' > $C
for n in 1 2; do
  p=$D/plan_$n; python3 -I /tools/f386_replay_groups.py --config $C --modules $D/permodule.mods --out $p --group-size $n --procs 1
  rm -f $p/out_0; LEAN_PATH="$D/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386ReplayGroups.lean $p $p/proc_0.list $p/out_0
  echo "group size $n: exit=$?"; for g in $(cat $p/proc_0.list); do echo "group $g holds $(tr '\n' ' ' < $p/g_$g.mods)"; done; cat $p/out_0
done
