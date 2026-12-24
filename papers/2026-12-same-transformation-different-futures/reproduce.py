#!/usr/bin/env python3
"""Recompute the paper's numerical results from its equations.

    python3 reproduce.py                          recompute and compare
    python3 reproduce.py --from-scratch NEW_DIR   write a fresh copy of every
                                                  output into NEW_DIR, compare
                                                  it, compare the paper's text,
                                                  plant errors in the model and
                                                  the text, and test the solver

Python 3.9 or newer, standard library only, about a minute on four cores.
"""
import argparse
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True
TOLERANCE = 1e-6
LOGS = {"planted errors": "PLANTED_ERRORS.txt", "solver tests": "SOLVER_TESTS.txt"}


def task(job):
    kind, name = job
    start = time.time()
    if kind == "checks":
        from model import checks
        out = dict(checks.GROUPS)[name]()
    else:
        from model import fixtures
        fn, arg = {n: (f, a) for n, f, a in fixtures.PARTS}[name]
        out = fn(arg)
    return kind, name, out, time.time() - start


def same(a, b, where=""):
    """First difference between two outputs, or None.

    Integers, fractions written as text and all other text agree exactly.
    Floating point values are finite and agree to 1e-6.
    """
    if isinstance(a, (bool, int, str)) or a is None or isinstance(b, (bool, int, str)) or b is None:
        return None if a == b and type(a) is type(b) else "%s: %r is not %r" % (where, a, b)
    if isinstance(a, float) and isinstance(b, float):
        if not (math.isfinite(a) and math.isfinite(b)):
            return "%s: %r and %r are not both finite" % (where, a, b)
        return None if abs(a - b) <= TOLERANCE * max(abs(a), abs(b)) else "%s: %r is not %r" % (where, a, b)
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return "%s: lengths %d and %d" % (where, len(a), len(b))
        pairs = ((x, y, "%s[%d]" % (where, i)) for i, (x, y) in enumerate(zip(a, b)))
    elif isinstance(a, dict) and isinstance(b, dict):
        if set(a) != set(b):
            return "%s: keys differ" % where
        pairs = ((a[k], b[k], "%s.%s" % (where, k)) for k in a)
    else:
        return "%s: types differ" % where
    return next((d for d in (same(x, y, w) for x, y, w in pairs) if d), None)


def compute(workers):
    from model import checks, fixtures
    jobs = [("checks", n) for n, _ in checks.GROUPS] + [("fixtures", n) for n, _, _ in fixtures.PARTS]
    results, fx, rows, clock = {}, {}, [], {}
    with ProcessPoolExecutor(workers) as pool:
        for kind, name, out, sec in pool.map(task, jobs):
            clock[name] = sec
            if kind == "checks":
                rows += [[name] + row for row in out[0]]
                results[name] = out[1]
            else:
                fx[name] = out
    return results, fx, rows


def report(rows):
    lines = ["Different Futures After the Same Signal Transformation",
             "Calculations: %d, passed: %d" % (len(rows), sum(r[4] for r in rows)), ""]
    group = None
    for g, tag, where, text, ok in rows:
        if g != group:
            lines += ["", g.upper()]
            group = g
        lines.append("%s  %s  %s: %s" % ("PASS" if ok else "FAIL", tag, where, text))
    return "\n".join(lines) + "\n"


def dump(path, obj):
    path.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")


def sums():
    """Files whose contents differ from SHA256SUMS, or are missing from it.

    Only the package's own folders are searched for unlisted files, so output
    written to a new folder beside them is not mistaken for part of it.
    """
    listed, bad = set(), []
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        listed.add(name)
        f = ROOT / name
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != digest:
            bad.append(name)
    own = {name.split("/")[0] for name in listed if "/" in name}
    here = {str(f.relative_to(ROOT)) for d in own for f in (ROOT / d).rglob("*") if f.is_file() and "__pycache__" not in f.parts}
    return bad + sorted("unlisted " + x for x in here - listed)


def main():
    if sys.flags.optimize:
        raise SystemExit("Run without -O: the calculations rely on assertions.")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--from-scratch", metavar="NEW_DIR", type=Path)
    ap.add_argument("--workers", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--write", action="store_true", help=argparse.SUPPRESS)
    args = ap.parse_args()
    start = time.time()
    failures = []

    out = args.from_scratch
    if out is not None:
        if out.exists():
            raise SystemExit("%s already exists. Give the name of a new directory." % out)
        out.mkdir(parents=True)
    results, fx, rows = compute(args.workers)
    results = json.loads(json.dumps(results))
    fx = json.loads(json.dumps(fx))
    text = report(rows)
    failed = [r for r in rows if not r[4]]
    print("calculations   %d of %d passed" % (len(rows) - len(failed), len(rows)))
    for r in failed:
        print("  FAIL", r[0], r[2], r[3])
    failures += failed

    if args.write:
        dump(ROOT / "outputs/results.json", results)
        dump(ROOT / "model/fixtures.json", fx)
        (ROOT / "model/TESTS.txt").write_text(text)
    if out is not None:
        dump(out / "results.json", results)
        dump(out / "fixtures.json", fx)
        (out / "TESTS.txt").write_text(text)
    for name, new in (("outputs/results.json", results), ("model/fixtures.json", fx)):
        d = same(json.loads((ROOT / name).read_text()), new, name)
        print("outputs        %s %s" % (name, "agrees" if d is None else "DIFFERS: " + d))
        failures += [d] if d else []
    if (ROOT / "model/TESTS.txt").read_text() != text:
        print("outputs        model/TESTS.txt DIFFERS")
        failures.append("TESTS.txt")

    # The paper's text against the numbers just computed.
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp) / "results.json"
        dump(fresh, results)
        jobs = [("paper text", [sys.executable, "-B", str(ROOT / "check_paper.py"), "--results", str(fresh)])]
        if out is not None or args.write:
            jobs += [("planted errors", [sys.executable, "-B", str(ROOT / "tests/test_mutations.py"), "--workers", str(args.workers)]),
                     ("solver tests", [sys.executable, "-B", str(ROOT / "tests/test_engine.py")])]
        for name, cmd in jobs:
            p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, cwd=tmp)
            tail = p.stdout.strip().splitlines()
            print("%-14s %s" % (name, tail[-1] if tail else "no output"))
            if p.returncode:
                print(p.stdout)
                failures.append(name)
            log = LOGS.get(name)
            if log and args.write:
                (ROOT / "outputs" / log).write_text(p.stdout)
            if log and out is not None:
                (out / log).write_text(p.stdout)
                if (ROOT / "outputs" / log).read_text() != p.stdout:
                    print("outputs        outputs/%s DIFFERS" % log)
                    failures.append(log)
    if not args.write:
        bad = sums()
        print("file hashes    %s" % ("all agree" if not bad else "PROBLEM: " + ", ".join(bad)))
        failures += bad
    print("%s in %.0f s" % ("FAILED" if failures else "REPRODUCED", time.time() - start))
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
