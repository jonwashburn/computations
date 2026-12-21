#!/usr/bin/env python3
"""Static module-level import DAG for a Lean 4 source tree (no build, nothing executed).

Level of evidence: MODULE level.  An edge A -> B means the header of A's file contains an import of
B.  This says what Lean must load to elaborate A; it does NOT say that any declaration of B is used
by a theorem of A.  (For declaration-level use a build is needed; see alpoge_cone.py for the corpus
that ships such data.)

Header grammar handled (Lean 4.34 module system): optional `module`, optional `prelude`, then any
number of `[public] [meta] import [all] <Module>`; line comments `--` and nestable block comments
`/- -/` may be interleaved.  Parsing stops at the first token that is not part of the header.

Usage:
  python3 -I import_dag.py --src-root <dir> --roots A.B,C.D --internal OAI,ComparatorChallenges \
        --out <outdir> [--targets targets.tsv]
  python3 -I import_dag.py --validate-view <graph.json.gz> --src-root <project>/src
        (compares the parser with the explorer's own files[].imports for every file of a view)

targets.tsv: one Python regex per line, matched with re.search against module names; for each, the
matching modules in the cone and a shortest import path from the nearest root are reported.
"""
import argparse
import gzip
import json
import os
import re
import sys
from collections import defaultdict, deque


def parse_header(text):
    """Return (imports, flags) where imports is a list of (module, modifiers-tuple)."""
    i, n = 0, len(text)
    out = []
    pending = []

    def skip_ws_comments(i):
        while i < n:
            c = text[i]
            if c in " \t\r\n":
                i += 1
            elif text.startswith("--", i):
                j = text.find("\n", i)
                i = n if j < 0 else j + 1
            elif text.startswith("/-", i):
                depth, i = 1, i + 2
                while i < n and depth:
                    if text.startswith("/-", i):
                        depth += 1
                        i += 2
                    elif text.startswith("-/", i):
                        depth -= 1
                        i += 2
                    else:
                        i += 1
            else:
                break
        return i

    def token(i):
        j = i
        while j < n and text[j] not in " \t\r\n":
            # a comment can start right after a module name
            if text.startswith("--", j) or text.startswith("/-", j):
                break
            j += 1
        return text[i:j], j

    flags = set()
    while True:
        i = skip_ws_comments(i)
        if i >= n:
            break
        tok, j = token(i)
        if tok in ("module", "prelude"):
            flags.add(tok)
            i = j
        elif tok in ("public", "meta", "private"):
            pending.append(tok)
            i = j
        elif tok == "import":
            i = skip_ws_comments(j)
            tok2, j2 = token(i)
            mods = list(pending)
            if tok2 == "all":
                mods.append("all")
                i = skip_ws_comments(j2)
                tok2, j2 = token(i)
            pending = []
            name = tok2.replace("«", "").replace("»", "")
            if not name:
                break
            out.append((name, tuple(mods)))
            i = j2
        else:
            break
    return out, flags


def mod_to_path(src_root, mod):
    return os.path.join(src_root, *mod.split(".")) + ".lean"


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def validate(view_graph, src_root):
    with gzip.open(view_graph, "rt", encoding="utf-8") as fh:
        G = json.load(fh)
    F = G["files"]
    mod = [f["path"].replace("/", ".") for f in F]
    inview = set(mod)
    bad = missing = 0
    total_edges = 0
    examples = []
    for k, f in enumerate(F):
        p = os.path.join(src_root, f["path"] + ".lean")
        if not os.path.exists(p):
            missing += 1
            continue
        imps, _ = parse_header(read(p))
        mine = {m for m, _ in imps if m in inview}
        theirs = {mod[j] for j in f["imports"]}
        total_edges += len(theirs)
        if mine != theirs:
            bad += 1
            if len(examples) < 5:
                examples.append({"file": f["path"], "only_parser": sorted(mine - theirs)[:5],
                                 "only_explorer": sorted(theirs - mine)[:5]})
    res = {"view_graph": view_graph, "files_in_view": len(F), "files_missing_on_disk": missing,
           "files_with_import_set_mismatch": bad, "explorer_import_edges": total_edges,
           "examples": examples}
    print(json.dumps(res, indent=1))
    return 0 if bad == 0 and missing == 0 else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-root", required=True)
    ap.add_argument("--roots")
    ap.add_argument("--internal", default="")
    ap.add_argument("--out")
    ap.add_argument("--targets")
    ap.add_argument("--validate-view")
    a = ap.parse_args()
    if a.validate_view:
        sys.exit(validate(a.validate_view, a.src_root))

    internal = tuple(p for p in a.internal.split(",") if p)

    def is_internal(m):
        return any(m == p or m.startswith(p + ".") for p in internal)

    roots = [r for r in a.roots.split(",") if r]
    depth = {}
    parent = {}
    imports = {}
    ext_imports = defaultdict(set)
    lines = {}
    missing = []
    hflags = {}
    dq = deque()
    for r in roots:
        depth[r] = 0
        parent[r] = None
        dq.append(r)
    while dq:
        m = dq.popleft()
        p = mod_to_path(a.src_root, m)
        if not os.path.exists(p):
            missing.append(m)
            imports[m] = []
            continue
        text = read(p)
        lines[m] = text.count("\n") + (0 if text.endswith("\n") or not text else 1)
        imps, fl = parse_header(text)
        hflags[m] = sorted(fl)
        imports[m] = imps
        for t, mods in imps:
            if is_internal(t):
                if t not in depth:
                    depth[t] = depth[m] + 1
                    parent[t] = m
                    dq.append(t)
            else:
                ext_imports[t].add(m)

    os.makedirs(a.out, exist_ok=True)
    cone = sorted(depth, key=lambda m: (depth[m], m))
    indeg = defaultdict(int)
    n_edges = 0
    with open(os.path.join(a.out, "edges.tsv"), "w", encoding="utf-8") as fh:
        fh.write("module\timports\tmodifiers\tinternal\n")
        for m in cone:
            for t, mods in imports[m]:
                fh.write("%s\t%s\t%s\t%d\n" % (m, t, " ".join(mods), 1 if is_internal(t) else 0))
                if is_internal(t):
                    indeg[t] += 1
                    n_edges += 1
    with open(os.path.join(a.out, "modules.tsv"), "w", encoding="utf-8") as fh:
        fh.write("module\tfile\thops_from_root\tlines\tn_internal_imports\tn_external_imports\tn_importers_in_cone\n")
        for m in cone:
            ni = sum(1 for t, _ in imports[m] if is_internal(t))
            ne = len(imports[m]) - ni
            fh.write("%s\t%s\t%d\t%d\t%d\t%d\t%d\n" % (
                m, "/".join(m.split(".")) + ".lean", depth[m], lines.get(m, -1), ni, ne, indeg[m]))
    with open(os.path.join(a.out, "externals.tsv"), "w", encoding="utf-8") as fh:
        fh.write("external_module\tn_importing_cone_modules\n")
        for t in sorted(ext_imports):
            fh.write("%s\t%d\n" % (t, len(ext_imports[t])))

    def dkey(m, k):
        parts = m.split(".")
        return ".".join(parts[:k]) if len(parts) > k else ".".join(parts[:-1]) or m

    for k in (2, 3, 4, 5):
        agg = defaultdict(lambda: [0, 0])
        for m in cone:
            e = agg[dkey(m, k)]
            e[0] += 1
            e[1] += max(lines.get(m, 0), 0)
        with open(os.path.join(a.out, "dirs_depth%d.tsv" % k), "w", encoding="utf-8") as fh:
            fh.write("namespace_prefix\tn_modules\tlines\n")
            for d in sorted(agg, key=lambda d: (-agg[d][0], d)):
                fh.write("%s\t%d\t%d\n" % (d, agg[d][0], agg[d][1]))

    def path_to(m):
        chain = []
        while m is not None:
            chain.append(m)
            m = parent[m]
        return list(reversed(chain))

    targets_out = []
    if a.targets:
        for line in open(a.targets, encoding="utf-8"):
            pat = line.rstrip("\n")
            if not pat or pat.startswith("#"):
                continue
            rx = re.compile(pat)
            hits = [m for m in cone if rx.search(m)]
            targets_out.append({"pattern": pat, "n_modules_in_cone": len(hits),
                                "modules": hits[:400],
                                "shortest_import_path_to_nearest": path_to(hits[0]) if hits else None})
        with open(os.path.join(a.out, "targets.json"), "w", encoding="utf-8") as fh:
            json.dump(targets_out, fh, indent=1)

    summary = {
        "src_root": a.src_root, "roots": roots, "internal_prefixes": list(internal),
        "level": "module (static import headers; not declaration-level use)",
        "n_modules_in_cone": len(cone), "n_internal_import_edges": n_edges,
        "n_distinct_external_modules_imported": len(ext_imports),
        "external_roots": dict(sorted(((k, v) for k, v in _ext_roots(ext_imports).items()),
                                      key=lambda kv: -kv[1])),
        "max_hops_from_root": max(depth.values()) if depth else 0,
        "total_lines": sum(v for v in lines.values()),
        "missing_internal_modules": missing,
        "modules_using_module_system_keyword": sum(1 for m in cone if "module" in hflags.get(m, [])),
    }
    with open(os.path.join(a.out, "summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))


def _ext_roots(ext_imports):
    r = defaultdict(int)
    for t in ext_imports:
        r[t.split(".")[0]] += 1
    return r


if __name__ == "__main__":
    main()
