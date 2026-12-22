#!/bin/sh
# Runs INSIDE the sandbox: the planted faults through the export and nanoda.
for m in Good ChangedDef Axiom Sorry Native SkipKernel; do ( EXTRA=/work/decoys/lib: /tools/f386_export.sh decoy_$m Decoy.Solution$m Decoy.goal; /tools/f386_nanoda.sh decoy_$m 2 ) > /work/second/decoy_$m.out 2>&1 & done; wait
for m in Good ChangedDef Axiom Sorry Native SkipKernel; do echo "=== $m"; cut -c1-420 /work/second/decoy_$m.out; done
