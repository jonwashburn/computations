#!/bin/bash
# Family 386 audit sandbox.  Runs a command with: no network (all namespaces unshared), the real
# home hidden, the pinned sources, the patched third-party checkout, the tools and the compiled
# Mathlib all read-only, and only $R/build writable.
# Any OAI/, P/ or Q/ output trees left in the compiled-Mathlib directory by other work are hidden, so that no
# module can resolve to them.  Set R (work folder) and MATHLIB (Mathlib checkout with compiled files) first.
# Usage: f386_sandbox.sh <command...>
set -eu
R=${R:?set R to the work folder}
TC=$HOME/.elan/toolchains/leanprover--lean4---v4.34.1
ML=${MATHLIB:?set MATHLIB to a Mathlib checkout with compiled files}/.lake
P=/mathlib_lake/packages
HIDE=(); for d in OAI P Q; do if [ -d "$ML/build/lib/lean/$d" ]; then HIDE+=(--tmpfs "/mathlib_lake/build/lib/lean/$d"); fi; done
exec bwrap --unshare-all --die-with-parent --new-session \
  --ro-bind /usr /usr --ro-bind /lib /lib --ro-bind /lib64 /lib64 --ro-bind /bin /bin \
  --proc /proc --dev /dev --tmpfs /tmp --tmpfs /home \
  --ro-bind "$TC" /toolchain \
  --ro-bind "$R/src/openai_math/lean" /src \
  --ro-bind "$R/src/ClassFieldTheory" /cft \
  --ro-bind "$ML" /mathlib_lake \
  "${HIDE[@]}" \
  --ro-bind "$R/tools" /tools \
  --bind "$R/build" /work \
  --setenv HOME /work/home --setenv PATH /toolchain/bin:/usr/bin:/bin \
  --setenv LEAN_PATH_BASE "/mathlib_lake/build/lib/lean:$P/batteries/.lake/build/lib/lean:$P/Qq/.lake/build/lib/lean:$P/aesop/.lake/build/lib/lean:$P/proofwidgets/.lake/build/lib/lean:$P/importGraph/.lake/build/lib/lean:$P/LeanSearchClient/.lake/build/lib/lean:$P/plausible/.lake/build/lib/lean:$P/Cli/.lake/build/lib/lean" \
  --chdir /work "$@"
