#!/usr/bin/env python3
"""Summarise a kernel-term closure (OaiClosureBody.lean output) against the static import cone.

Usage:
  python3 -I oai_closure_report.py --closure <name>.jsonl --cone-modules <out/openai/E/modules.tsv> \
      --out <outdir> [--targets targets.tsv]
targets.tsv: one regex per line matched against constant names (re.search).

Outputs: summary.json, used_modules.tsv, unused_modules.tsv, internal_constants.tsv, targets.json
Level of evidence: CONSTANT level (kernel terms: the type and the value of every constant reachable
from the root theorems), from a build of the cone made by this team.
"""
import argparse
import json
import os
import re
from collections import defaultdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--closure", required=True)
    ap.add_argument("--cone-modules", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--targets")
    a = ap.parse_args()
    rows = {}
    summary = None
    with open(a.closure, encoding="utf-8") as fh:
        for line in fh:
            o = json.loads(line)
            if "summary" in o:
                summary = o["summary"]
            else:
                rows[o["i"]] = o
    cone = []
    with open(a.cone_modules, encoding="utf-8") as fh:
        next(fh)
        for line in fh:
            p = line.rstrip("\n").split("\t")
            cone.append((p[0], int(p[2]), int(p[3])))
    cone_set = {m for m, _, _ in cone}
    per_mod = defaultdict(lambda: defaultdict(int))
    for o in rows.values():
        if o.get("int"):
            per_mod[o["m"]][o["k"]] += 1
    used_mods = set(per_mod)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "used_modules.tsv"), "w", encoding="utf-8") as fh:
        fh.write("module\thops_from_root_by_import\tlines\tclosure_constants\tthm\tdef\tother\n")
        for m, hops, lines in cone:
            if m in used_mods:
                k = per_mod[m]
                tot = sum(k.values())
                fh.write("%s\t%d\t%d\t%d\t%d\t%d\t%d\n" % (
                    m, hops, lines, tot, k.get("thm", 0), k.get("def", 0),
                    tot - k.get("thm", 0) - k.get("def", 0)))
    unused = [(m, hops, lines) for m, hops, lines in cone if m not in used_mods]
    with open(os.path.join(a.out, "unused_modules.tsv"), "w", encoding="utf-8") as fh:
        fh.write("module\thops_from_root_by_import\tlines\n")
        for m, hops, lines in unused:
            fh.write("%s\t%d\t%d\n" % (m, hops, lines))
    with open(os.path.join(a.out, "internal_constants.tsv"), "w", encoding="utf-8") as fh:
        fh.write("idx\tname\tmodule\tkind\tbfs_parent\tn_internal_deps\tn_external_deps\n")
        for i in sorted(rows):
            o = rows[i]
            if o.get("int"):
                fh.write("%d\t%s\t%s\t%s\t%d\t%d\t%d\n" % (
                    i, o["n"], o["m"], o["k"], o["p"], len(o["d"]), o["xd"]))

    def path(i):
        chain = []
        seen = set()
        while i not in seen:
            seen.add(i)
            chain.append(i)
            i = rows[i]["p"]
        chain.reverse()
        return [{"name": rows[j]["n"], "module": rows[j]["m"], "kind": rows[j]["k"]} for j in chain]

    targets_out = []
    if a.targets:
        for line in open(a.targets, encoding="utf-8"):
            pat = line.rstrip("\n")
            if not pat or pat.startswith("#"):
                continue
            rx = re.compile(pat)
            hits = sorted(i for i, o in rows.items() if o.get("int") and rx.search(o["n"]))
            targets_out.append({
                "pattern": pat, "n_constants_in_closure": len(hits),
                "first": [{"name": rows[i]["n"], "module": rows[i]["m"], "kind": rows[i]["k"]} for i in hits[:25]],
                "shortest_dependency_path_to_first": path(hits[0]) if hits else None})
        with open(os.path.join(a.out, "targets.json"), "w", encoding="utf-8") as fh:
            json.dump(targets_out, fh, ensure_ascii=False, indent=1)

    by_dir = defaultdict(lambda: [0, 0, 0])
    for m, hops, lines in cone:
        parts = m.split(".")
        d = ".".join(parts[:4]) if len(parts) > 4 else ".".join(parts[:-1])
        by_dir[d][0] += 1
        if m in used_mods:
            by_dir[d][1] += 1
            by_dir[d][2] += sum(per_mod[m].values())
    with open(os.path.join(a.out, "dirs_depth4_used.tsv"), "w", encoding="utf-8") as fh:
        fh.write("namespace_prefix\tmodules_in_import_cone\tmodules_with_closure_constant\tclosure_constants\n")
        for d in sorted(by_dir, key=lambda d: -by_dir[d][0]):
            fh.write("%s\t%d\t%d\t%d\n" % (d, by_dir[d][0], by_dir[d][1], by_dir[d][2]))

    res = {
        "level": "constant (kernel terms) from our sandboxed build",
        "lean_summary": summary,
        "import_cone_modules": len(cone),
        "internal_modules_with_a_closure_constant": len(used_mods),
        "closure_modules_outside_import_cone_list": sorted(used_mods - cone_set)[:20],
        "import_cone_modules_with_no_closure_constant": len(unused),
        "lines_in_unused_modules": sum(l for _, _, l in unused),
        "lines_in_cone": sum(l for _, _, l in cone),
        "internal_constants_by_kind": dict(sorted(
            ((k, sum(per_mod[m].get(k, 0) for m in per_mod)) for k in
             {kk for m in per_mod for kk in per_mod[m]}), key=lambda kv: -kv[1])),
    }
    with open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    for t in targets_out:
        print("== %s  n=%d" % (t["pattern"], t["n_constants_in_closure"]))
        if t["shortest_dependency_path_to_first"]:
            for h, s in enumerate(t["shortest_dependency_path_to_first"]):
                print("    %2d %-9s %s   [%s]" % (h, s["kind"], s["name"], s["module"]))


if __name__ == "__main__":
    main()
