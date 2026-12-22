#!/bin/sh
# Runs INSIDE the sandbox: what an export holds.  Usage: f386_export_summary.sh <label>
D=/work/second; f=$D/$1.ndjson; export LC_ALL=C
grep -a -E '^\{"(axiom|def|thm|opaque|quot|inductive)"' "$f" > "$D/$1.decls"
{ echo "== $1"; echo "records by kind:"; cut -d'"' -f2 "$D/$1.decls" | sort | uniq -c
python3 -I - "$f" "$D/$1.decls" <<'P'
import json, re, sys
f, d = sys.argv[1:]; need = {}; ax = []; last = None; n = {}
for l in open(d):
    o = json.loads(l); k = next(iter(o)); v = o[k]
    if k == "axiom": ax.append(v["name"])
    if k == "thm": last = v["name"]; need[last] = 1
# names are stored as a tree; rebuild only what is asked for
want = {"weakBSD", "finite_tateShafarevich", "birch_swinnerton_dyer", "tate_divisors_surface", "tate_divisors_surface_integral", "cor10"}
name = {0: ""}
for l in open(f, encoding="utf-8"):
    if l.startswith('{"in"'):
        o = json.loads(l); s = o.get("str"); x = o.get("num")
        name[o["in"]] = (name[s["pre"]] + "." + s["str"]) if s else (name[x["pre"]] + "." + str(x["i"]))
print("axioms:", sorted(name[a][1:] for a in ax)); print("the theorems asked for, present as theorems:", sorted(name[t][1:] for t in need if name[t].rsplit(".", 1)[-1] in want and name[t].count("private") == 0))
P
} > "$D/$1.summary.txt" 2>&1; cat "$D/$1.summary.txt"
