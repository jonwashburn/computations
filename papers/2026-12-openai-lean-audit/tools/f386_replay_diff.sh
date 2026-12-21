#!/bin/sh
# Runs INSIDE the sandbox: replay each module that holds a differing copy of a duplicated name, one module per process, 17 at a time.
cd /work/diffreplay
ls c_* | xargs -P 17 -I{} sh -c "LEAN_PATH=\"/work/lib:\$LEAN_PATH_BASE\" /toolchain/bin/lean --run /tools/F386ReplayCount.lean {} out_{} > log_{} 2>&1; echo exit=\$? >> log_{}"
cat out_* | sort > ALL.txt; echo "OK $(grep -c "^OK" ALL.txt) FAIL $(grep -c "^FAIL" ALL.txt)" > SUMMARY.txt
