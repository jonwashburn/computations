#!/bin/bash
# Compile one Lean file from an audit folder inside the no-network sandbox (Lean 4.34.1, Mathlib d13f23b,
# plus the compiled OAI and ComparatorChallenges modules, all read-only).
# Usage: f386_lean_check.sh <audit folder name under $R/audit> <file.lean> [extra lean args]
# Only $R/audit/<name> is writable.  Output goes to stdout/stderr; redirect it to a log yourself.
set -eu
R=${R:?set R to the work folder}
name=$1; file=$2; shift 2
TC=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1
ML=${MATHLIB:?set MATHLIB to a Mathlib checkout with compiled files}/.lake
P=/mathlib_lake/packages
mkdir -p "$R/audit/$name/.home"
HIDE=(); for d in OAI P Q; do if [ -d "$ML/build/lib/lean/$d" ]; then HIDE+=(--tmpfs "/mathlib_lake/build/lib/lean/$d"); fi; done
exec bwrap --unshare-all --die-with-parent --new-session \
  --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /bin /bin \
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /home \
  --ro-bind "$TC" /toolchain \
  --ro-bind "$R/src/openai_math/lean" /src \
  --ro-bind "$ML" /mathlib_lake \
  "${HIDE[@]}" \
  --ro-bind "$R/build/lib" /oai_lib \
  --bind "$R/audit/$name" /work \
  --setenv HOME /work/.home --setenv PATH /toolchain/bin:/usr/bin:/bin \
  --setenv LEAN_PATH "/oai_lib:/mathlib_lake/build/lib/lean:$P/batteries/.lake/build/lib/lean:$P/Qq/.lake/build/lib/lean:$P/aesop/.lake/build/lib/lean:$P/proofwidgets/.lake/build/lib/lean:$P/importGraph/.lake/build/lib/lean:$P/LeanSearchClient/.lake/build/lib/lean:$P/plausible/.lake/build/lib/lean:$P/Cli/.lake/build/lib/lean" \
  --chdir /work /toolchain/bin/lean -j2 "$@" "$file"
