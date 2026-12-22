#!/bin/sh
# Runs INSIDE the sandbox: export the unchanged copy and the six altered copies of the function-field statement file.
T=OAI.ArithmeticGeometry.FunctionField.Comparator.birch_swinnerton_dyer; export EXTRA=/work/decoys_large/lib:
for n in Control FieldWeakened FieldDropped LimitChanged InstanceChanged ExponentSign ClauseDropped; do /tools/f386_export.sh dl_$n DecoyLarge.$n $T & done; wait
