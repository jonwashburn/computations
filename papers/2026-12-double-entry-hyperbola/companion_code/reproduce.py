"""Computes everything again, from the programs alone, in a new folder.

    python3 reproduce.py --from-scratch <new folder outside this one> [--paper <main.tex>]

What it does, in this order:
  1. refuses optimized Python (-O, PYTHONOPTIMIZE), because that switches the checks off;
  2. checks every file of this package against SHA256SUMS and refuses files that are not listed;
  3. refuses a target folder that already holds something, or that lies inside the package;
  4. copies the programs and the manuscript. Nothing that was computed before is copied;
  5. runs the programs there, each in one thread, in a clean environment, with fixed seeds: tests and numbers, twice, and
     compares the two runs byte by byte;
  6. compares the new numbers with published/fixtures.json, the ones that paper, page and film use;
  7. writes the tables and the figures;
  8. tries the formulas and theorems of the paper on random numbers, works out every calculated number a second time without the engine,
     and runs the tests that damage the manuscript, the programs, the numbers and this run on purpose;
  9. compares the manuscript with the new numbers, and its tables and formulas with the ones in paper_map.json.

Exit code 0 means that every step passed, 1 that one failed, 2 that the run was refused. Needs mpmath (requirements.txt), nothing else.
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
PROGRAMS = ["exact_algebra.py", "yinyang_engine.py", "build_fixtures.py", "make_tables.py", "make_figures.py", "check_paper.py", "paper_map.json", "reproduce.py", "README.md", "requirements.txt"]
TESTS = ["tests/test_formulas.py", "tests/test_check_paper.py", "tests/test_programs.py", "tests/test_reproduce.py", "tests/stub_paper.tex", "tests/stub_map.json"]
IGNORED = {"__pycache__", ".pytest_cache", ".DS_Store", ".git"}          # what a system leaves in a folder by itself, and "._name" of a Mac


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
    """every listed file is there and unchanged, and nothing else is there"""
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
    problems = [f"{n} is missing" for n in sorted(set(listed) - there)] + [f"{n} is not listed in SHA256SUMS" for n in sorted(there - set(listed))]
    problems += [f"{n} was changed" for n in sorted(there & set(listed)) if sha256(os.path.join(HERE, n)) != listed[n]]
    if problems:
        refuse("the package is not as distributed: " + "; ".join(problems))
    return len(listed)


def clean_environment():
    """only what Python needs to start and to find its packages; no settings that could change a result"""
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP", "TMP", "HOME", "USERPROFILE", "APPDATA") if k in os.environ}
    env.update({"LC_ALL": "C.UTF-8", "TZ": "UTC", "PYTHONHASHSEED": "0", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUTF8": "1", "MPMATH_NOGMPY": "1"})
    env.update({k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS")})
    return env


def version_of_mpmath():
    """asked in the environment in which the programs run"""
    r = subprocess.run([sys.executable, "-B", "-c", "import mpmath; print(mpmath.__version__)"], cwd=HERE, env=clean_environment(), capture_output=True, text=True)
    if r.returncode:
        refuse("the package mpmath is not installed for this Python; python3 -m pip install -r requirements.txt")
    return r.stdout.strip()


# ------------------------------------------------------------------------------------- comparing two sets of numbers

def differences(new, old, path="", tol=1e-12, floor=1.0):
    """Walks through both. Every text has to be the same, every number within the tolerance of its leaf or table. A number with a name of
    its own is compared relative to its size, however small it is; in a table a small entry may miss by the tolerance itself. Two kinds of
    number depend on how a machine rounds: a miss only has to stay under the bound beside it, and the bound has to be the same; and the
    form of J that subtracts, which is there as a warning, only has to miss by at least one half of the value."""
    out = []
    if isinstance(old, dict):
        if not isinstance(new, dict) or set(new) != set(old):
            return [f"{path}: other keys"]
        if "worst_miss" in old and "bound" in old:
            miss, bound = new["worst_miss"].get("value"), old["bound"]["value"]
            out += [] if isinstance(miss, (int, float)) and 0 <= miss < bound else [f"{path}: a miss of {miss}, the bound is {bound}"]
            new, old = ({k: dict(v, value=0) if k == "worst_miss" else v for k, v in x.items()} for x in (new, old))
        if "depends on rounding" in str(old.get("note")):
            value = new["value"]
            out += [] if isinstance(value, (int, float)) and value >= 0.5 else [f"{path}: {value}, at least 0.5 was expected"]
            new, old = dict(new, value=0), dict(old, value=0)
        here = old.get("tol", tol) if not isinstance(old.get("tol"), dict) else tol
        for k in old:
            out += differences(new[k], old[k], f"{path}.{k}" if path else k, here, 0.0 if k == "value" and old[k] != 0 else 1.0)
        return out
    if isinstance(old, list):
        if not isinstance(new, list) or len(new) != len(old):
            return [f"{path}: another length"]
        size = max([1.0 if floor else 0.0] + [abs(b) for b in old if isinstance(b, (int, float))])          # both parts of a complex number are measured by the larger one
        for i, (a, b) in enumerate(zip(new, old)):
            out += differences(a, b, f"{path}[{i}]", tol, size)
        return out
    if isinstance(old, bool) or old is None or isinstance(old, str) or isinstance(old, int) and isinstance(new, int):
        return [] if new == old and type(new) is type(old) else [f"{path}: {new!r} instead of {old!r}"]
    if isinstance(new, (int, float)) and not isinstance(new, bool) and math.isfinite(new) and abs(new - old) <= max(tol, 1e-13) * max(floor, abs(old)):
        return []
    return [f"{path}: {new!r} instead of {old!r}"]


def count_tags(x, tag=None, found=None):
    """how many numbers carry which tag; a number inside a table takes the tag of the table"""
    found = {} if found is None else found
    if isinstance(x, dict):
        tag = x.get("tag", tag)
        for k, v in x.items():
            if k not in ("tol", "exact", "tag"):
                count_tags(v, tag, found)
    elif isinstance(x, list):
        for v in x:
            count_tags(v, tag, found)
    elif isinstance(x, (int, float)) and not isinstance(x, bool) and tag:
        found[tag] = found.get(tag, 0) + 1
    return found


# ------------------------------------------------------------------------------------- the run

def main():
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        refuse("optimized Python switches the checks off; run without -O and without PYTHONOPTIMIZE")
    if sys.version_info < (3, 9):
        refuse("Python 3.9 or newer is needed")
    a = argparse.ArgumentParser(description="Computes everything again from the programs alone.")
    a.add_argument("--from-scratch", metavar="FOLDER", required=True, help="a new folder outside this package")
    a.add_argument("--paper", help="the manuscript, main.tex; the default is ../paper/main.tex, beside this folder")
    a.add_argument("--without-paper", action="store_true", help="leave out step 9; the run then says that the manuscript was not compared")
    o = a.parse_args()
    target, package = os.path.realpath(o.from_scratch), os.path.realpath(HERE)
    if target == package or target.startswith(package + os.sep):
        refuse("the new folder lies inside the package")
    if os.path.exists(target) and (not os.path.isdir(target) or os.listdir(target)):
        refuse("the target folder already holds something; earlier results are never used again")
    listed = check_package()

    paper = o.paper
    if not paper and not o.without_paper:
        paper = os.path.join(HERE, "..", "paper", "main.tex")
        if not os.path.isfile(paper):
            refuse("no manuscript beside this folder (../paper/main.tex); name it with --paper, or say --without-paper")
    if paper:
        sys.path.insert(0, HERE)
        sys.dont_write_bytecode = True
        import check_paper
        try:
            manuscript = check_paper.read_source(paper)          # with \input files written out, without comments
        except (OSError, ValueError) as e:
            refuse(f"the manuscript cannot be read: {e}")
    with_mpmath = version_of_mpmath()
    os.makedirs(os.path.join(target, "tests"), exist_ok=True)
    for name in PROGRAMS + TESTS:
        shutil.copyfile(os.path.join(HERE, name), os.path.join(target, name))
    if paper:
        os.makedirs(os.path.join(target, "paper"))
        with open(os.path.join(target, "paper", "main.tex"), "w", encoding="utf-8") as f:
            f.write(manuscript)

    report, started = [], time.time()

    def say(line):
        print(line, flush=True)
        report.append(line)
    say("The Double-Entry Hyperbola: everything computed again from the programs")
    say(f"Python {platform.python_version()} with mpmath {with_mpmath} on {platform.system()} {platform.machine()}, one thread; {listed} files of the package agree with SHA256SUMS")
    with open(os.path.join(HERE, "requirements.txt"), encoding="utf-8") as f:
        pinned = next(line.split("==")[1].split()[0] for line in f if line.startswith("mpmath=="))
    if with_mpmath != pinned:
        say(f"NOTE  requirements.txt names mpmath {pinned}. With {with_mpmath} the last digits may differ; every number is still compared within its tolerance")
    failed = []

    def steps(*jobs):
        """programs that do not depend on each other run side by side, each one in a single thread"""
        running = [(what, subprocess.Popen([sys.executable, "-B", *args], cwd=target, env=clean_environment(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding="utf-8"))
                   for what, args in jobs]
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

    if steps(("tests and numbers", ["build_fixtures.py", "out"]), ("the same a second time", ["build_fixtures.py", "again"])):
        verdict("both runs give the same bytes", [n for n in ("fixtures.json", "TESTS.txt", "PAPER_KEYS.txt")
                                                  if sha256(os.path.join(target, "out", n)) != sha256(os.path.join(target, "again", n))], "3 files")
        mine, theirs = os.path.join(target, "out", "fixtures.json"), os.path.join(HERE, "published", "fixtures.json")
        with open(mine, encoding="utf-8") as f:
            new = json.load(f)
        with open(theirs, encoding="utf-8") as f:
            old = json.load(f)
        tags = count_tags(new)
        verdict("the new numbers are the published ones", differences(new, old), f"{sum(tags.values())} numbers, " + ", ".join(f"{n} {t}" for t, n in sorted(tags.items()))
                + ("; the two files are the same byte for byte" if sha256(mine) == sha256(theirs) else "; every number agrees within its tolerance"))
        jobs = [("tables", ["make_tables.py", "out", os.path.join("out", "tables")]),
                ("formulas on random numbers, and every calculated number a second time", [os.path.join("tests", "test_formulas.py")]),
                ("a damaged manuscript is noticed", [os.path.join("tests", "test_check_paper.py")]),
                ("bad input and wrong rules are noticed", [os.path.join("tests", "test_programs.py")]),
                ("runs that must be refused are refused", [os.path.join("tests", "test_reproduce.py")])]
        if paper:
            jobs.append(("the manuscript", ["check_paper.py", "--paper", os.path.join("paper", "main.tex"), "--numbers", os.path.join("out", "fixtures.json"), "--map", "paper_map.json"]))
        steps(*jobs)
        if os.path.isdir(os.path.join(target, "out", "tables")):
            steps(("figures", ["make_figures.py", os.path.join("out", "tables"), os.path.join("out", "figures")]))
        if not paper:
            say("NOTE  the manuscript was not compared (--without-paper)")
    say(f"{'EVERYTHING PASSED' if not failed else 'FAILED: ' + '; '.join(failed)}  ({time.time() - started:.0f} s)")
    with open(os.path.join(target, "REPORT.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(report) + "\n")
    with open(os.path.join(target, "SHA256SUMS"), "w", encoding="utf-8") as f:
        for n in sorted(set(files_in(target)) - {"SHA256SUMS"}):
            f.write(f"{sha256(os.path.join(target, n))}  {n}\n")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
