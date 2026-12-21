#!/bin/sh
# Runs INSIDE the sandbox.  Usage: f386_replay_groups.sh <plan dir under /work> <N processes> [libdir]
set -u
d=$1; n=$2; lib=${3:-/work/lib}
i=0
while [ $i -lt $n ]; do
  ( LEAN_PATH="$lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386ReplayGroups.lean "$d" "$d/proc_$i.list" "$d/out_$i" > "$d/log_$i" 2>&1; echo "exit=$?" >> "$d/log_$i" ) &
  i=$((i+1))
done
wait
cat "$d"/out_* > "$d/ALL.txt"
echo "groups OK: $(grep -c '^OK ' "$d/ALL.txt")  FAIL: $(grep -c '^FAIL ' "$d/ALL.txt")"
