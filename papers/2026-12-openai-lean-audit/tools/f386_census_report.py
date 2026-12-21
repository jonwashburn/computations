"""Summarise the census: what a by-name kernel replay submits and what it leaves out."""
import collections, glob, os, sys
R = sys.argv[1]
rows = []
for f in sorted(glob.glob(R + "/build/census/out_part_*.tsv")):
    for l in open(f, encoding="utf-8"):
        rows.append(l.rstrip("\n").split("\t"))
bad = [r for r in rows if len(r) != 6]
print("declarations", len(rows), "malformed", len(bad), "modules", len({r[1] for r in rows}), "of", sum(1 for _ in open(R + "/build/replay_modules.txt")))
print("by safety", dict(collections.Counter(r[3] for r in rows)))
print("not safe, by kind", dict(collections.Counter((r[3], r[2]) for r in rows if r[3] != "safe")))
print("not safe, by top folders", collections.Counter(".".join(r[1].split(".")[:3]) for r in rows if r[3] != "safe").most_common(8))
safe = [r for r in rows if r[3] == "safe"]
by = collections.defaultdict(list)
for r in safe: by[r[0]].append(r)
dup = {n: v for n, v in by.items() if len(v) > 1}
print("safe declarations", len(safe), "distinct names", len(by), "names in more than one module", len(dup), "copies of those", sum(map(len, dup.values())))
print("duplicated, by kinds", collections.Counter(tuple(sorted({r[2] for r in v})) for v in dup.values()).most_common())
print("duplicated names whose copies differ in type hash", sum(len({r[4] for r in v}) > 1 for v in dup.values()), " in value hash", sum(len({r[5] for r in v}) > 1 for v in dup.values()))
chal = lambda m: m.startswith("ComparatorChallenges")
split = collections.Counter("statement files only" if all(chal(r[1]) for r in v) else "statement file and library" if any(chal(r[1]) for r in v) else "library only" for v in dup.values())
print("where", dict(split))
print("library-only by last name part", collections.Counter(n.rsplit(".", 1)[-1].rstrip("0123456789") for n, v in dup.items() if not any(chal(r[1]) for r in v)).most_common(12))
print("names whose copies differ in value hash (a copy per module):")
for n, v in sorted(dup.items()):
    if len({r[5] for r in v}) > 1: print("  ", n, "|", ", ".join(sorted({r[2] for r in v})), "|", ", ".join(sorted(r[1] for r in v)))
print("modules holding a duplicated name", len({r[1] for v in dup.values() for r in v}))
