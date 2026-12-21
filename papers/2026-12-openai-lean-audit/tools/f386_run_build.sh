#!/bin/sh
# Runs INSIDE the sandbox.  Usage: f386_run_build.sh <logdir name> <comma-separated roots> [workers] [threads]
set -eu
logs=$1; roots=$2; workers=${3:-26}; threads=${4:-2}
exec python3 -I /tools/f386_build.py --config /tools/f386_cfg.json --roots "$roots" \
  --out /work/lib --logs "/work/$logs" --lean-path "$LEAN_PATH_BASE" --workers "$workers" --threads "$threads"
