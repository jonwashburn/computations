#!/bin/sh
# Run in the audit folder after f386_second_exports.sh and f386_statement_exports.sh (and, for the controls, f386_decoys_large.sh and
# f386_statement_decoys.sh): are the theorems the second checker read the theorems of the statement files?  Needs Python with numpy, not Lean.
S=build/second; X=build/extract; P=OAI.ArithmeticGeometry.FunctionField.Comparator; same() { o=$1; a=$2; b=$3; shift 3; python3 -I tools/f386_statement_in_export.py $S/$a.ndjson $S/$b.ndjson "$@" > $S/$o.txt 2>&1 & }
same same_BSD st_BSD BSD WeierstrassCurve.Affine.Rat.weakBSD
same same_ShaFiniteness st_ShaFiniteness ShaFiniteness WeierstrassCurve.Affine.Rat.finite_tateShafarevich
same same_ShaAV st_ShaAV ShaAV SAV.AbVar.finite_tateShafarevich
same same_TateDivisorsSurface st_TateDivisorsSurface FunctionField $P.tate_divisors_surface $P.tate_divisors_surface_integral
same same_FunctionFieldBSD st_FunctionFieldBSD FunctionField $P.birch_swinnerton_dyer
for n in Control FieldWeakened FieldDropped LimitChanged InstanceChanged ExponentSign ClauseDropped; do [ -f $S/dl_$n.ndjson ] && same dl_$n dl_$n FunctionField $P.birch_swinnerton_dyer; done
wait
# does each export hold every declaration our closure walk reached, and what is the rest?
count() { l=$1; shift; python3 -I tools/f386_export_counts.py $S/$l.ndjson "$@" > $S/counts_$l.txt 2>&1 & }
count BSD $X/BSD.jsonl; count ShaFiniteness $X/ShaFiniteness.jsonl; count ShaAV $X/ShaAV.jsonl; count FunctionField $X/FunctionFieldBSD.jsonl $X/TateDivisorsSurface.jsonl
wait; grep -H RESULT $S/same_*.txt $S/dl_*.txt; cat $S/counts_*.txt
