"""Shared core of the kernel closures: intersect the declarations outside Mathlib and Lean, by name.
Usage: f386_shared_core.py <folder with <endpoint>.jsonl from the closure walker>"""
import collections, json, sys
from concurrent.futures import ProcessPoolExecutor
D = sys.argv[1]
E = ["BSD", "ShaFiniteness", "ShaAV", "TateDivisorsSurface", "FunctionFieldBSD", "ERH", "ClassicalABC"]
def load(e):
    out = {}
    for l in open(f"{D}/{e}.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r.get("int"): out[r["n"]] = r["m"]
    return out
if __name__ == "__main__":
    with ProcessPoolExecutor(7) as ex: S = dict(zip(E, ex.map(load, E)))
    n = {e: set(S[e]) for e in E}
    print("outside Mathlib and Lean:", {e: len(n[e]) for e in E})
    nf, ff = E[:3], E[3:5]
    core = set.intersection(*(n[e] for e in E[:5]))
    print("three number-field endpoints:", len(set.intersection(*(n[e] for e in nf))))
    print("two Tate-Shafarevich endpoints:", len(n["ShaFiniteness"] & n["ShaAV"]))
    print("two function-field files:", len(n[ff[0]] & n[ff[1]]), "; Tate only:", len(n[ff[0]] - n[ff[1]]))
    print("one of each kind:", sorted(len(n[a] & n[b]) for a in nf for b in ff))
    print("all five:", len(core), "; also in the extended Riemann hypothesis:", len(core & n["ERH"]))
    print("share of each closure, percent:", {e: round(100 * len(core) / len(n[e]), 1) for e in E[:5]})
    print("core by folder:", collections.Counter(".".join(S["BSD"][x].split(".")[:4]) for x in core).most_common(6))
    for t in ("OAI.NumberTheory.Transcendence.Tensor.Diagonal.NoCrossing", "OAI.NumberTheory.Transcendence.Tensor.Diagonal.CrossingRule"):
        print(t.rsplit(".", 1)[-1], {e: t in n[e] for e in E})
