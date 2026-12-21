#!/bin/bash
# Compare the compiled Mathlib the audit used with a fresh download of the same commit, file by file (SHA-256).
set -u
R=${R:?set R to the work folder}
USED=${MATHLIB:?set MATHLIB to the Mathlib checkout the audit used}/.lake
FRESH=$R/mathlib_fresh/.lake
mkdir -p $R/out/mathlib_hashes; cd $R/out/mathlib_hashes
h() { cd "$1" && find build/lib/lean packages -type f \( -name "*.olean" -o -name "*.olean.server" -o -name "*.olean.private" \) \
  -not -path "build/lib/lean/OAI/*" -not -path "build/lib/lean/P/*" -not -path "build/lib/lean/Q/*" -print0 | xargs -0 -P 12 -n 200 sha256sum | sort -k2; }
h $USED > $R/out/mathlib_hashes/used.txt & h $FRESH > $R/out/mathlib_hashes/fresh.txt & wait
python3 -I - <<P
u=dict(reversed(l.split(None,1)) for l in open("used.txt")); f=dict(reversed(l.split(None,1)) for l in open("fresh.txt"))
u={k.strip():v for k,v in u.items()}; f={k.strip():v for k,v in f.items()}
both=u.keys()&f.keys()
print("compiled files used", len(u), "fresh", len(f), "in both", len(both), "identical", sum(u[k]==f[k] for k in both), "different", sum(u[k]!=f[k] for k in both))
print("only in used", len(u.keys()-f.keys()), sorted(u.keys()-f.keys())); print("only in fresh", len(f.keys()-u.keys()), sorted(f.keys()-u.keys())[:12])
print("different:", [k for k in sorted(both) if u[k]!=f[k]][:12])
P
