#!/usr/bin/env python3
"""Split a module list into N chunk files, round-robin over the sorted list.
Usage: python3 -I f386_replay_split.py <list> <outdir> <N>"""
import os, sys
lst, out, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
mods = sorted({l.strip() for l in open(lst) if l.strip()})
os.makedirs(out, exist_ok=True)
for f in os.listdir(out):
    os.remove(os.path.join(out, f))
for i in range(n):
    with open(os.path.join(out, "chunk_%d" % i), "w") as fh:
        fh.write("\n".join(mods[i::n]) + "\n")
print(len(mods), "modules in", n, "chunks")
