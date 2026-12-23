"""Computes everything again, from the programs alone, in a new folder.

    python3 reproduce.py --from-scratch <new folder outside this one> [--paper <main.tex>] [--without-paper]

What it does, in this order:
  1. refuses optimized Python (-O, -OO, PYTHONOPTIMIZE), because that switches checks off;
  2. checks every file of this package against SHA256SUMS and refuses files that are missing, modified, or unlisted;
  3. refuses a target folder that already holds something or lies inside this package;
  4. copies only the source programs, adversarial tests, and (when supplied) the expanded manuscript.
     No precomputed fixtures, tables, or figures are ever copied;
  5. runs build_fixtures.py TWICE in clean, single-threaded, deterministic environments and verifies
     that fixtures.json, TESTS.txt, and PAPER_KEYS.txt agree byte for byte between the two runs;
  6. compares the newly computed fixtures.json against published/fixtures.json (every key, tag, exact fraction,
     tolerance, rounding bound, and table cell);
  7. generates all CSV tables (with explicit epistemic provenance tags) and SVG figures from scratch;
  8. runs independent second-route verification without the engine, plus adversarial tests that mutate signs,
     swap decoy rows, flip inequality bounds, damage provenance tags, inject wrong formulas, and test refusals;
  9. when a manuscript is supplied (or ../paper/main.tex is present and complete), runs check_paper.py against
     the freshly computed fixtures.json.

Exit code 0 means every step passed, 1 means a verification failure, 2 means the run was refused.
Needs Python 3.9+ and mpmath (see requirements.txt), nothing else.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = [
    "aperture_binding_engine.py",
    "build_fixtures.py",
    "make_tables.py",
    "make_figures.py",
    "check_paper.py",
    "reproduce.py",
    "README.md",
    "requirements.txt",
]
OPTIONAL_PROGRAMS = ["paper_map.json"]
TESTS = [
    "tests/test_independent.py",
    "tests/test_check_paper.py",
    "tests/test_programs.py",
    "tests/test_reproduce.py",
    "tests/stub_paper.tex",
    "tests/stub_map.json",
]
IGNORED = {"__pycache__", ".pytest_cache", ".DS_Store", ".git"}


def refuse(why):
    print("REFUSED:", why)
    sys.exit(2)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def files_in(folder):
    for base, dirs, names in os.walk(folder):
        dirs[:] = sorted(d for d in dirs if d not in IGNORED)
        for n in sorted(names):
            if n not in IGNORED and not n.startswith("._"):
                yield os.path.relpath(os.path.join(base, n), folder).replace(os.sep, "/")


def check_package():
    """every listed file is present and unchanged, and no unlisted file is present"""
    path = os.path.join(HERE, "SHA256SUMS")
    if not os.path.isfile(path):
        refuse("SHA256SUMS is missing")
    listed = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            digest, gap, name = line.rstrip("\n").partition("  ")
            if len(digest) != 64 or not gap or not name:
                refuse("SHA256SUMS cannot be read")
            listed[name] = digest
    there = set(files_in(HERE)) - {"SHA256SUMS"}
    problems = [f"{n} is missing" for n in sorted(set(listed) - there)]
    problems += [f"{n} is not listed in SHA256SUMS" for n in sorted(there - set(listed))]
    problems += [f"{n} was changed" for n in sorted(there & set(listed)) if sha256(os.path.join(HERE, n)) != listed[n]]
    if problems:
        refuse("the package is not as distributed: " + "; ".join(problems))
    return len(listed)


def clean_environment():
    """minimal deterministic single-threaded environment"""
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP", "TMP", "HOME", "USERPROFILE", "APPDATA") if k in os.environ}
    env.update({
        "LC_ALL": "C.UTF-8",
        "TZ": "UTC",
        "PYTHONHASHSEED": "0",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONUTF8": "1",
        "MPMATH_NOGMPY": "1",
    })
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[k] = "1"
    return env


def version_of_mpmath():
    r = subprocess.run([sys.executable, "-B", "-c", "import mpmath; print(mpmath.__version__)"], cwd=HERE, env=clean_environment(), capture_output=True, text=True)
    if r.returncode:
        refuse("the package mpmath is not installed for this Python; python3 -m pip install -r requirements.txt")
    return r.stdout.strip()


# ------------------------------------------------------------------------------------- comparing two sets of numbers

def differences(new, old, path="", tol=1e-12):
    """Compares regenerated fixtures against published fixtures across every leaf, tag, exact fraction, bound, and table cell.
    Comparison rules (evaluated independently per leaf or table cell; never scaled by other cells in a row):
      - dicts/lists: identical keys/lengths;
      - paired worst_miss/bound dicts: worst_miss is verified strictly below bound, then masked for cross-platform rounding while bound matches literally;
      - exact integers, booleans, None, strings, exact fractions, and tol/bound metadata: literal type-and-value equality (an integer reference never accepts a float);
      - nonzero floating references: relative tolerance |new - old| <= tol * |old| (respecting requested tol directly, with no hidden floor);
      - zero floating references: absolute tolerance |new| <= tol."""
    out = []
    if isinstance(old, dict):
        if not isinstance(new, dict) or set(new) != set(old):
            return [f"{path}: other keys"]
        if "worst_miss" in old and "bound" in old:
            miss = new["worst_miss"].get("value")
            bound = old["bound"]["value"]
            if not (isinstance(miss, (int, float)) and not isinstance(miss, bool) and 0 <= miss < bound):
                out.append(f"{path}: a miss of {miss}, the bound is {bound}")
            new = {k: dict(v, value=0) if k == "worst_miss" else v for k, v in new.items()}
            old = {k: dict(v, value=0) if k == "worst_miss" else v for k, v in old.items()}
        here = old.get("tol", tol) if not isinstance(old.get("tol"), dict) else tol
        for k in old:
            subpath = f"{path}.{k}" if path else k
            if k == "tol" and not isinstance(old[k], dict):
                if new[k] != old[k] or type(new[k]) is not type(old[k]):
                    out.append(f"{subpath}: {new[k]!r} instead of {old[k]!r}")
                continue
            if k == "bound" and isinstance(old[k], dict) and isinstance(new[k], dict) and "value" in old[k]:
                if new[k].get("value") != old[k].get("value") or type(new[k].get("value")) is not type(old[k].get("value")):
                    out.append(f"{subpath}.value: {new[k].get('value')!r} instead of {old[k].get('value')!r}")
            out += differences(new[k], old[k], subpath, here)
        return out
    if isinstance(old, list):
        if not isinstance(new, list) or len(new) != len(old):
            return [f"{path}: another length"]
        for i, (a, b) in enumerate(zip(new, old)):
            out += differences(a, b, f"{path}[{i}]", tol)
        return out
    if isinstance(old, (bool, int, str)) or old is None:
        return [] if (type(new) is type(old) and new == old) else [f"{path}: {new!r} instead of {old!r}"]
    if isinstance(old, float) and isinstance(new, (int, float)) and not isinstance(new, bool) and math.isfinite(new):
        limit = tol * abs(old) if old != 0.0 else tol
        if abs(new - old) <= limit:
            return []
    return [f"{path}: {new!r} instead of {old!r}"]


def count_tags(x, tag=None, found=None):
    """counts numeric occurrences by provenance tag, respecting per-column table tags when present."""
    found = {} if found is None else found
    if isinstance(x, dict):
        if "rows" in x and "columns" in x:
            col_tags = x.get("column_tags")
            t_default = x.get("tag", tag)
            for row in x["rows"]:
                for idx, val in enumerate(row):
                    if isinstance(val, (int, float)) and not isinstance(val, bool):
                        ct = col_tags[idx] if (col_tags and idx < len(col_tags)) else t_default
                        if ct:
                            found[ct] = found.get(ct, 0) + 1
            return found
        tag = x.get("tag", tag)
        for k, v in x.items():
            if k not in ("tol", "exact", "tag", "column_tags", "exact_rows"):
                count_tags(v, tag, found)
    elif isinstance(x, list):
        for v in x:
            count_tags(v, tag, found)
    elif isinstance(x, (int, float)) and not isinstance(x, bool) and tag:
        found[tag] = found.get(tag, 0) + 1
    return found


def count_named_leaves(x, found=None):
    """counts distinct named numeric leaves (excluding table cell arrays)."""
    found = {} if found is None else found
    if isinstance(x, dict):
        if "rows" in x and "columns" in x:
            return found
        if "value" in x and "tag" in x and isinstance(x["value"], (int, float)) and not isinstance(x["value"], bool):
            t = x["tag"]
            found[t] = found.get(t, 0) + 1
            return found
        for v in x.values():
            count_named_leaves(v, found)
    return found


# ------------------------------------------------------------------------------------- the run

def main():
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        refuse("optimized Python switches the checks off; run without -O and without PYTHONOPTIMIZE")
    if sys.version_info < (3, 9):
        refuse("Python 3.9 or newer is needed")
    a = argparse.ArgumentParser(description="Computes everything again from the source programs alone.")
    a.add_argument("--from-scratch", metavar="FOLDER", required=True, help="a new folder outside this package")
    a.add_argument("--paper", help="the manuscript, main.tex; default is ../paper/main.tex beside this folder")
    a.add_argument("--without-paper", action="store_true", help="skip manuscript verification; the report records this explicitly")
    o = a.parse_args()

    target, package = os.path.realpath(o.from_scratch), os.path.realpath(HERE)
    if target == package or target.startswith(package + os.sep):
        refuse("the new folder lies inside the package")
    if os.path.exists(target) and (not os.path.isdir(target) or os.listdir(target)):
        refuse("the target folder already holds something; earlier results are never reused")

    listed = check_package()

    paper = o.paper
    if not paper and not o.without_paper:
        paper = os.path.join(HERE, "..", "paper", "main.tex")
        if not os.path.isfile(paper):
            refuse("no manuscript beside this folder (../paper/main.tex); pass --paper PATH or --without-paper")
    manuscript = None
    if paper:
        sys.path.insert(0, HERE)
        sys.dont_write_bytecode = True
        import check_paper
        try:
            manuscript = check_paper.read_source(paper)
        except (OSError, ValueError) as e:
            refuse(f"the manuscript cannot be read: {e}")

    with_mpmath = version_of_mpmath()
    os.makedirs(os.path.join(target, "tests"), exist_ok=True)
    copy_list = list(PROGRAMS) + [p for p in OPTIONAL_PROGRAMS if os.path.isfile(os.path.join(HERE, p))] + list(TESTS)
    for name in copy_list:
        shutil.copyfile(os.path.join(HERE, name), os.path.join(target, name))
    if manuscript is not None:
        os.makedirs(os.path.join(target, "paper"), exist_ok=True)
        with open(os.path.join(target, "paper", "main.tex"), "w", encoding="utf-8") as f:
            f.write(manuscript)

    report, started = [], time.time()

    def say(line):
        print(line, flush=True)
        report.append(line)

    say("The Aperture Law, Conscious Binding, and Continuity: from-scratch reproduction")
    say(f"Python {platform.python_version()} with mpmath {with_mpmath} on {platform.system()} {platform.machine()}, single-threaded; {listed} package files verified against SHA256SUMS")
    with open(os.path.join(HERE, "requirements.txt"), encoding="utf-8") as f:
        pinned = next(line.split("==")[1].split()[0] for line in f if line.startswith("mpmath=="))
    if with_mpmath != pinned:
        say(f"NOTE  requirements.txt pins mpmath {pinned}; running with {with_mpmath} (all values checked within tolerance)")

    failed = []

    def steps(*jobs):
        running = [
            (what, subprocess.Popen([sys.executable, "-B", *args], cwd=target, env=clean_environment(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8"))
            for what, args in jobs
        ]
        good = True
        for what, r in running:
            lines = r.communicate()[0].strip().split("\n")
            say(f"{'PASS' if r.returncode == 0 else 'FAIL'}  {what}: {lines[-1]}")
            if r.returncode:
                good = False
                failed.append(what)
                for x in lines[-60:]:
                    say("      " + x)
        return good

    def verdict(what, problems, good):
        say(f"{'FAIL' if problems else 'PASS'}  {what}: {f'{len(problems)} differences' if problems else good}")
        if problems:
            failed.append(what)
            for x in problems[:40]:
                say("      " + x)

    if steps(("tests and fixtures (run 1)", ["build_fixtures.py", "out"]), ("tests and fixtures (run 2)", ["build_fixtures.py", "again"])):
        verdict(
            "both runs give identical bytes",
            [n for n in ("fixtures.json", "TESTS.txt", "PAPER_KEYS.txt") if sha256(os.path.join(target, "out", n)) != sha256(os.path.join(target, "again", n))],
            "3 files byte-for-byte identical",
        )
        mine = os.path.join(target, "out", "fixtures.json")
        theirs = os.path.join(HERE, "published", "fixtures.json")
        with open(mine, encoding="utf-8") as f:
            new = json.load(f)
        with open(theirs, encoding="utf-8") as f:
            old = json.load(f)
        tags = count_tags(new)
        leaves = count_named_leaves(new)
        verdict(
            "regenerated numbers match published/fixtures.json",
            differences(new, old),
            f"{sum(leaves.values())} named numeric leaves (" + ", ".join(f"{n} {t}" for t, n in sorted(leaves.items())) + "); "
            + f"{sum(tags.values())} total tagged numeric occurrences incl. tables (" + ", ".join(f"{n} {t}" for t, n in sorted(tags.items())) + ")"
            + ("; byte-for-byte identical" if sha256(mine) == sha256(theirs) else "; every value agrees within tolerance"),
        )
        jobs = [
            ("CSV tables", ["make_tables.py", "out", os.path.join("out", "tables")]),
            ("independent second-route verification", [os.path.join("tests", "test_independent.py")]),
            ("adversarial manuscript and README checker tests", [os.path.join("tests", "test_check_paper.py")]),
            ("adversarial engine and rule-mutation tests", [os.path.join("tests", "test_programs.py")]),
            ("reproduce.py refusal and diff tests", [os.path.join("tests", "test_reproduce.py")]),
        ]
        if manuscript is not None:
            cp_args = ["check_paper.py", "--paper", os.path.join("paper", "main.tex"), "--numbers", os.path.join("out", "fixtures.json")]
            if os.path.isfile(os.path.join(target, "paper_map.json")):
                cp_args += ["--map", "paper_map.json"]
            jobs.append(("manuscript check", cp_args))
        steps(*jobs)
        if os.path.isdir(os.path.join(target, "out", "tables")):
            steps(("SVG figures", ["make_figures.py", os.path.join("out", "tables"), os.path.join("out", "figures")]))
        if manuscript is None:
            say("NOTE  the manuscript was not compared (--without-paper)")

    say(f"{'EVERYTHING PASSED' if not failed else 'FAILED: ' + '; '.join(failed)}  ({time.time() - started:.1f} s)")
    with open(os.path.join(target, "REPORT.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(target, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for n in sorted(set(files_in(target)) - {"SHA256SUMS"}):
            f.write(f"{sha256(os.path.join(target, n))}  {n}\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
