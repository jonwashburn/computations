#!/bin/sh
# Runs INSIDE the sandbox.  Bounded-memory kernel replay of every module listed in the chunk files
# /work/replay/chunk_0 .. chunk_<N-1> (made beforehand by f386_replay_split.py), one process each.
# Usage: f386_replay_all.sh <N> [libdir]
set -u
n=$1; lib=${2:-/work/lib}
D=/work/replay
i=0
while [ $i -lt $n ]; do
  ( LEAN_PATH="$lib:$LEAN_PATH_BASE" /toolchain/bin/lean --run /tools/F386Replay.lean "$D/chunk_$i" "$D/out_$i" > "$D/log_$i" 2>&1; echo "exit=$?" >> "$D/log_$i" ) &
  i=$((i+1))
done
wait
cat "$D"/out_* > "$D/ALL.txt"
echo "OK: $(grep -c '^OK ' "$D/ALL.txt")  FAIL: $(grep -c '^FAIL ' "$D/ALL.txt")"
cat "$D"/log_* | sort | uniq -c
