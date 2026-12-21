#!/bin/sh
# Runs INSIDE the sandbox: census of every compiled module, ten readers side by side.
cd /work/census
for p in part_0?; do LEAN_PATH="/work/lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386Census.lean $p out_$p.tsv > log_$p 2>&1 & done
wait
wc -l out_part_*.tsv | tail -1; cat log_part_*
