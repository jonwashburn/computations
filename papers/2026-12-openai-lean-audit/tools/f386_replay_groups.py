#!/usr/bin/env python3
"""Plan a grouped kernel replay.

The modules to replay are put in a topological order of the import graph and cut into consecutive
groups.  Because imports only point backwards in that order, every module that a group member
imports from outside the group comes before the whole group and does not depend on it.  For each
group the plan lists its modules and the outside modules they import; F386ReplayGroups.lean then
loads those imports and adds the group's declarations to that environment through the kernel.
Every module is replayed in exactly one group, relative to imports that are replayed in theirs.

Usage: python3 -I f386_replay_groups.py --config cfg.json --modules list.txt --skip covered.txt
           --out dir --group-size 200 --procs 12 [--map /src=/abs ...]
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from import_dag import parse_header

ap = argparse.ArgumentParser()
ap.add_argument("--config", required=True); ap.add_argument("--modules", required=True)
ap.add_argument("--skip", action="append", default=[]); ap.add_argument("--out", required=True)
ap.add_argument("--group-size", type=int, default=200); ap.add_argument("--procs", type=int, default=12)
ap.add_argument("--map", action="append", default=[])
a = ap.parse_args()
cfg = json.load(open(a.config)); remap = dict(m.split("=", 1) for m in a.map)

def src_of(m):
    for t in cfg["trees"]:
        for p in t["prefixes"]:
            if m == p or m.startswith(p + "."):
                return os.path.join(remap.get(t["src_root"], t["src_root"]), *m.split(".")) + ".lean"
    return None

mods = [l.strip() for l in open(a.modules) if l.strip()]
skip = set()
for f in a.skip:
    skip |= {l.strip() for l in open(f) if l.strip()}
todo = [m for m in mods if m not in skip]
imports = {}
for m in todo:
    imps, _ = parse_header(open(src_of(m), encoding="utf-8", errors="replace").read())
    imports[m] = [x for x, _ in imps]
todo_set = set(todo)
order, seen = [], set()
for root in sorted(todo):
    st = [(root, 0)]
    while st:
        m, i = st.pop()
        if m in seen and i == 0:
            continue
        seen.add(m)
        ds = [d for d in imports[m] if d in todo_set]
        if i < len(ds):
            st.append((m, i + 1))
            if ds[i] not in seen:
                st.append((ds[i], 0))
        else:
            order.append(m)
assert len(order) == len(todo) and len(set(order)) == len(todo)
pos = {m: i for i, m in enumerate(order)}
for m in todo:
    for d in imports[m]:
        if d in todo_set:
            assert pos[d] < pos[m]
os.makedirs(a.out, exist_ok=True)
for f in os.listdir(a.out):
    os.remove(os.path.join(a.out, f))
groups = [order[i:i + a.group_size] for i in range(0, len(order), a.group_size)]
for k, g in enumerate(groups):
    gs = set(g)
    out_imps = sorted({d for m in g for d in imports[m] if d not in gs})
    open(os.path.join(a.out, "g_%d.mods" % k), "w").write("\n".join(g) + "\n")
    open(os.path.join(a.out, "g_%d.imports" % k), "w").write("\n".join(out_imps) + "\n")
for i in range(a.procs):
    open(os.path.join(a.out, "proc_%d.list" % i), "w").write("".join("%d\n" % k for k in range(len(groups)) if k % a.procs == i))
print("modules to replay: %d (skipped as already replayed: %d); groups: %d; processes: %d" % (len(todo), len(mods) - len(todo), len(groups), a.procs))
