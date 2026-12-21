#!/usr/bin/env python3
"""Text hygiene scan over exactly the source files of a build cone.

Level of evidence: TEXT.  Comments and string literals are removed first, then each pattern is
searched.  A hit says the token occurs in code; it does not say the kernel accepted anything
unusual (the kernel-level statements are the axiom lists and the replay).  A zero says the token
does not occur in the scanned files.

Usage: python3 -I f386_hygiene.py --status <status.tsv> --config <cfg.json> --out <outdir> [--map /src=/abs/path ...]
The module list is every module with state built or reused in status.tsv.
"""
import argparse
import json
import os
import re
from collections import defaultdict

PATTERNS = [
    ("sorry", r"\bsorry\b"),
    ("admit", r"\badmit\b"),
    ("axiom_declaration", r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|public\s+|noncomputable\s+|unsafe\s+)*axiom\b"),
    ("native_decide", r"\bnative_decide\b"),
    ("ofReduceBool_or_trustCompiler", r"\b(?:ofReduceBool|reduceBool|trustCompiler|ofReduceNat|reduceNat)\b"),
    ("implemented_by", r"implemented_by"),
    ("extern_attribute", r"@\[\s*extern\b|\bextern\s+\""),
    ("unsafe", r"\bunsafe\b"),
    ("opaque_declaration", r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:private\s+|protected\s+|public\s+|noncomputable\s+|unsafe\s+)*opaque\b"),
    ("partial_def", r"\bpartial\s+def\b"),
    ("run_cmd_or_run_elab_or_run_meta", r"\brun_cmd\b|\brun_elab\b|\brun_meta\b"),
    ("eval_command", r"(?m)^\s*#eval\b"),
    ("initialize", r"(?m)^\s*(?:builtin_)?initialize\b"),
    ("skipKernelTC", r"skipKernelTC"),
    ("debug_option", r"set_option\s+debug\."),
    ("addDecl_or_env_edit", r"\baddDecl\b|\baddAndCompile\b|\bmodifyEnv\b|\bsetEnv\b|addDeclWithoutChecking|\bEnvironment\.add\b"),
    ("csimp_attribute", r"@\[[^\]]*\bcsimp\b"),
    ("elab_or_macro_or_syntax", r"(?m)^\s*(?:scoped\s+|local\s+)?(?:elab|macro|syntax|macro_rules|elab_rules|declare_syntax_cat)\b"),
    ("bv_decide", r"\bbv_decide\b"),
    ("decide_kernel", r"decide\s*\+kernel|\bdecide!\b"),
    ("meta_import", r"(?m)^\s*(?:public\s+)?meta\s+import\b"),
    ("set_option_maxHeartbeats", r"set_option\s+maxHeartbeats"),
    ("set_option_backward", r"set_option\s+backward\."),
]


def strip(text):
    """Remove line comments, nestable block comments and string literals (keeps line structure)."""
    out = []
    i, n = 0, len(text)
    depth = 0
    while i < n:
        c = text[i]
        if depth:
            if text.startswith("/-", i):
                depth += 1
                i += 2
            elif text.startswith("-/", i):
                depth -= 1
                i += 2
            else:
                if c == "\n":
                    out.append("\n")
                i += 1
            continue
        if text.startswith("/-", i):
            depth = 1
            i += 2
            continue
        if text.startswith("--", i):
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        if c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                if text[j] == "\\":
                    j += 1
                if j < n and text[j] == "\n":
                    out.append("\n")
                j += 1
            out.append('""')
            i = j + 1
            continue
        out.append(c)
        i += 1
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--status", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--map", action="append", default=[])
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    remap = dict(m.split("=", 1) for m in a.map)
    mods = {}
    for line in open(a.status, encoding="utf-8"):
        p = line.rstrip("\n").split("\t")
        if len(p) >= 2 and p[1] in ("built", "reused"):
            mods[p[0]] = p[1]

    def src_of(m):
        for t in cfg["trees"]:
            for pre in t["prefixes"]:
                if m == pre or m.startswith(pre + "."):
                    root = remap.get(t["src_root"], t["src_root"])
                    return os.path.join(root, *m.split(".")) + ".lean"
        return None

    rx = [(k, re.compile(p)) for k, p in PATTERNS]
    counts = defaultdict(int)
    files_with = defaultdict(set)
    samples = defaultdict(list)
    by_prefix = defaultdict(lambda: defaultdict(int))
    n_files = n_lines = 0
    missing = []
    for m in sorted(mods):
        p = src_of(m)
        if p is None or not os.path.exists(p):
            missing.append(m)
            continue
        raw = open(p, encoding="utf-8", errors="replace").read()
        n_files += 1
        n_lines += raw.count("\n") + 1
        code = strip(raw)
        lines = None
        for k, r in rx:
            for mo in r.finditer(code):
                counts[k] += 1
                files_with[k].add(m)
                top = ".".join(m.split(".")[:3])
                by_prefix[k][top] += 1
                if len(samples[k]) < 40:
                    if lines is None:
                        lines = code.split("\n")
                    ln = code.count("\n", 0, mo.start()) + 1
                    samples[k].append("%s:%d: %s" % (m, ln, lines[ln - 1].strip()[:160]))
    os.makedirs(a.out, exist_ok=True)
    res = {
        "level": "text scan of the cone's source files with comments and string literals removed",
        "modules_scanned": n_files, "lines_scanned": n_lines, "modules_missing_source": missing,
        "patterns": {k: {"regex": p, "hits": counts[k], "files": len(files_with[k]),
                         "by_namespace_prefix": dict(sorted(by_prefix[k].items(), key=lambda kv: -kv[1])[:12]),
                         "samples": samples[k]} for k, p in PATTERNS},
    }
    with open(os.path.join(a.out, "hygiene.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=1)
    print("modules scanned: %d, lines: %d, missing sources: %d" % (n_files, n_lines, len(missing)))
    for k, _ in PATTERNS:
        print("%-36s hits=%-7d files=%d" % (k, counts[k], len(files_with[k])))


if __name__ == "__main__":
    main()
