#!/bin/sh
# Collect the second checker's results into two receipts.  Run in the audit folder on the host.
S=build/second; O=out/receipts; short() { sed -e 's/ *$//' "$1"; }
{ echo "Second checker: nanoda, an independent Lean type checker written in Rust"
echo; echo "nanoda_lib    https://github.com/ammkrn/nanoda_lib       commit $(git -C second_checker/nanoda_lib rev-parse HEAD)"
echo "lean4export   https://github.com/leanprover/lean4export  commit $(git -C second_checker/lean4export rev-parse HEAD), built with Lean 4.34.1"
echo "binaries      nanoda_bin $(sha256sum $S/bin/nanoda_bin | cut -c1-64)"; echo "              lean4export $(sha256sum $S/bin/lean4export | cut -c1-64)"
echo; echo "settings used for every run (tools/f386_nanoda.sh); FunctionField shown"; cat $S/FunctionField.config.json
echo; echo "== The six theorems with everything they depend on, Mathlib and Lean's core included"
for l in BSD ShaFiniteness ShaAV FunctionField; do short $S/$l.export.txt; echo "exporter messages: $(wc -c < $S/$l.export.err) bytes"; short $S/$l.nanoda.txt; short $S/$l.summary.txt | tail -n +2; echo; done
echo "== SAV.cor10, the Selmer corank theorem that has no statement file"
short $S/Selmer.export.txt; echo "exporter messages: $(wc -c < $S/Selmer.export.err) bytes"; short $S/Selmer.nanoda.txt; short $S/Selmer.summary.txt | tail -n +2; echo
echo "Declaration counts against our own closure walk (tools/f386_export_counts.py):"; cat $S/counts_*.txt; echo
echo "The message \"Unable to print axioms\" is about printing: the settings ask for no axiom listing. An axiom outside the three named stops the run (see the controls)."
echo; echo "== Controls: six small solutions to a toy statement"
for l in Good ChangedDef Axiom Sorry Native SkipKernel; do short $S/decoy_$l.nanoda.txt | cut -c1-420; done
echo "ChangedDef weakens a definition and is a correct proof of the weaker statement, so a type checker accepts it; the statement comparison is what catches it."
echo; echo "== Control at full size: one proof in the middle of the function-field export replaced by its own statement (tools/f386_break_export.py)"
short $S/FF_broken.nanoda.txt | cut -c1-420; } > $O/second_checker.txt
{ echo "Is the theorem nanoda accepted the theorem of OpenAI's statement file?"
echo "Comparison of two export files in Python (tools/f386_statement_in_export.py), Mathlib and Lean's core included."
echo "An export does not preserve implicit/explicit marks: lean4export writes one copy of expressions equal up to names and marks. In the compiled files the marks agree."; echo
for l in BSD ShaFiniteness ShaAV TateDivisorsSurface FunctionFieldBSD; do echo "== $l.lean   ($(sed 's/.*bytes/bytes/' $S/st_$l.export.txt))"; cat $S/same_$l.txt; echo; done
echo "== Controls: the function-field statement file unchanged, and with six changes planted one at a time"
for n in Control FieldWeakened FieldDropped LimitChanged InstanceChanged ExponentSign ClauseDropped; do echo "-- $n   ($(grep -h "^=== $n " build/decoys_large/out/report_$n.txt | sed "s/^=== $n *//"))"; cut -c1-330 $S/dl_$n.txt; done; } > $O/second_checker_statements.txt
wc $O/second_checker*.txt
