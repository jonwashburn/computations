"""Recomputes every test, number, table, and figure from scratch in a fresh folder.

    python3 reproduce.py --from-scratch <new folder outside this one> [--paper <main.tex>] [--without-paper]

Steps executed in order:
  1. Refuses optimized Python (-O, -OO, PYTHONOPTIMIZE) so runtime assertions remain active.
  2. Refuses a target folder inside this package or any target that already holds files (no cached intermediates).
  3. Verifies every file of this package against SHA256SUMS and refuses modified, missing, or unlisted files.
  4. Copies only source scripts, tests, and the expanded manuscript (when supplied); copies nothing from published/.
  5. Runs build_fixtures.py twice in clean, deterministic, single-threaded environments and verifies byte-for-byte identity
     of fixtures.json, TESTS.txt, and PAPER_KEYS.txt across both runs.
  6. Compares the regenerated fixtures.json, TESTS.txt, and PAPER_KEYS.txt against published/.
  7. Regenerates all provenance-tagged CSV tables (make_tables.py) and standalone SVG plots (make_figures.py).
  8. Runs the independent second-route verification suite and all adversarial mutation test suites in tests/.
  9. Checks the manuscript (main.tex) against the freshly regenerated fixtures.json via check_paper.py (unless --without-paper).

Exit codes: 0 = everything passed, 1 = a verification step failed, 2 = run refused before computing.
Standard library only (Python 3.9 or newer).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import re
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = [
    "counts_engine.py",
    "build_fixtures.py",
    "make_tables.py",
    "make_figures.py",
    "check_paper.py",
    "paper_map.json",
    "reproduce.py",
    "README.md",
    "requirements.txt",
    "LICENSE",
    ".gitattributes",
]
TESTS = [
    "tests/test_independent.py",
    "tests/test_programs.py",
    "tests/test_check_paper.py",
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


def check_package(folder=HERE):
    """verifies that every distributed file matches SHA256SUMS and no unlisted files exist"""
    path = os.path.join(folder, "SHA256SUMS")
    if not os.path.isfile(path):
        refuse("SHA256SUMS is missing")
    listed = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            digest, gap, name = line.rstrip("\n").partition("  ")
            if len(digest) != 64 or not gap or not name:
                refuse("SHA256SUMS cannot be read")
            listed[name] = digest
    there = set(files_in(folder)) - {"SHA256SUMS"}
    problems = [f"{n} is missing" for n in sorted(set(listed) - there)] + [f"{n} is not listed in SHA256SUMS" for n in sorted(there - set(listed))]
    problems += [f"{n} was changed" for n in sorted(there & set(listed)) if sha256(os.path.join(folder, n)) != listed[n]]
    if problems:
        refuse("the package is not as distributed: " + "; ".join(problems))
    return len(listed)


def clean_environment():
    """deterministic single-threaded environment with no optimization flags"""
    env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "TMPDIR", "TEMP", "TMP", "HOME", "USERPROFILE", "APPDATA") if k in os.environ}
    env.update({
        "LC_ALL": "C.UTF-8",
        "TZ": "UTC",
        "PYTHONHASHSEED": "0",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONUTF8": "1",
    })
    env.update({k: "1" for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS")})
    return env


# ------------------------------------------------------------------------------------- comparing two sets of numbers

def differences(new, old, path="", tol=1e-12):
    """Deep per-component comparison of regenerated fixtures.json against published/fixtures.json.
    Exact integers must match exact integers (0 never matches a tiny float); nonzero floats use per-component
    relative tolerance max(tol, 1e-13) * |old|; floating-point zeros use absolute tolerance max(tol, 1e-13)."""
    out = []
    if isinstance(old, dict):
        if not isinstance(new, dict) or set(new) != set(old):
            return [f"{path}: other keys"]
        here = old.get("tol", tol) if not isinstance(old.get("tol"), dict) else tol
        if here is None:
            here = tol
        for k in old:
            out += differences(new[k], old[k], f"{path}.{k}" if path else k, here)
        return out
    if isinstance(old, list):
        if not isinstance(new, list) or len(new) != len(old):
            return [f"{path}: another length"]
        for i, (a, b) in enumerate(zip(new, old)):
            out += differences(a, b, f"{path}[{i}]", tol)
        return out
    if isinstance(old, bool) or old is None or isinstance(old, str):
        return [] if new == old and type(new) is type(old) else [f"{path}: {new!r} instead of {old!r}"]
    if isinstance(old, int):
        return [] if isinstance(new, int) and not isinstance(new, bool) and new == old else [f"{path}: {new!r} instead of {old!r}"]
    if isinstance(new, (int, float)) and not isinstance(new, bool) and math.isfinite(new):
        bound = max(tol, 1e-13) * (abs(old) if old != 0 else 1.0)
        if abs(new - old) <= bound:
            return []
    return [f"{path}: {new!r} instead of {old!r}"]


VALID_TAGS = frozenset({"[Calculated]", "[Model input / derived bound]", "[Estimated]", "[Assumed]"})


def count_tags(x, tag=None, found=None, untagged=None):
    """counts numeric values per epistemic provenance tag, strictly validating tag vocabulary, table row shapes
    (no silent truncation via zip), and all sibling keys alongside column-tagged tables;
    also records any untagged numeric components if untagged list is supplied."""
    found = {} if found is None else found
    if tag is not None and tag not in VALID_TAGS:
        raise ValueError(f"unrecognized provenance tag: {tag!r}")
    if isinstance(x, dict):
        if "tag" in x and x["tag"] not in VALID_TAGS:
            raise ValueError(f"unrecognized provenance tag: {x['tag']!r}")
        tag = x.get("tag", tag)
        if "rows" in x and "column_tags" in x:
            ctags = x["column_tags"]
            if "columns" in x and len(ctags) != len(x["columns"]):
                raise ValueError(f"column_tags length {len(ctags)} != columns length {len(x['columns'])}")
            for ctag in ctags:
                if ctag not in VALID_TAGS:
                    raise ValueError(f"unrecognized provenance tag: {ctag!r}")
            for row_idx, row in enumerate(x["rows"]):
                if len(row) != len(ctags):
                    raise ValueError(f"table row {row_idx} length {len(row)} != column_tags length {len(ctags)}")
                for cell, ctag in zip(row, ctags):
                    count_tags(cell, ctag, found, untagged)
        for k, v in x.items():
            if k in ("tol", "exact", "tag", "meta", "column_tags"):
                continue
            if k == "rows" and "column_tags" in x:
                continue
            count_tags(v, tag, found, untagged)
    elif isinstance(x, list):
        for v in x:
            count_tags(v, tag, found, untagged)
    elif isinstance(x, (int, float)) and not isinstance(x, bool):
        if tag:
            found[tag] = found.get(tag, 0) + 1
        elif untagged is not None:
            untagged.append(x)
    return found


# ------------------------------------------------------------------------------------- the run

def main():
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        refuse("optimized Python switches the checks off; run without -O and without PYTHONOPTIMIZE")
    if sys.version_info < (3, 9):
        refuse("Python 3.9 or newer is needed")
    a = argparse.ArgumentParser(description="Recomputes everything from scratch in a fresh folder.")
    a.add_argument("--from-scratch", metavar="FOLDER", required=True, help="a new folder outside this package")
    a.add_argument("--paper", help="the manuscript main.tex; default is ../paper/main.tex beside this folder")
    a.add_argument("--without-paper", action="store_true", help="skip manuscript checking; the report notes that no manuscript was compared")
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
            refuse("no manuscript beside this folder (../paper/main.tex); name it with --paper, or pass --without-paper")
    if paper:
        sys.path.insert(0, HERE)
        sys.dont_write_bytecode = True
        import check_paper
        try:
            manuscript = check_paper.read_source(paper)
        except (OSError, ValueError) as e:
            refuse(f"the manuscript cannot be read: {e}")

    os.makedirs(os.path.join(target, "tests"), exist_ok=True)
    for name in PROGRAMS + TESTS:
        shutil.copyfile(os.path.join(HERE, name), os.path.join(target, name))
    if paper:
        os.makedirs(os.path.join(target, "paper"))
        with open(os.path.join(target, "paper", "main.tex"), "w", encoding="utf-8") as f:
            f.write(manuscript)
        paper_src_dir = os.path.dirname(os.path.abspath(paper))
        for m in re.finditer(r"\\bibliography\s*\{([^}]*)\}", manuscript):
            for bname in (b.strip() for b in m[1].split(",") if b.strip()):
                fname = bname if bname.endswith(".bib") else bname + ".bib"
                src_bib = os.path.join(paper_src_dir, fname)
                if os.path.isfile(src_bib):
                    shutil.copyfile(src_bib, os.path.join(target, "paper", os.path.basename(fname)))

    report, started = [], time.time()

    def say(line):
        print(line, flush=True)
        report.append(line)

    say("Why Light and Gravity Are the Only Long-Range Forces (Helicity-Preserving Long-Range Forces, Universal Coupling, and the Missing Axiom for Gravity): full from-scratch reproduction")
    say(f"Python {platform.python_version()} (standard library only) on {platform.system()} {platform.machine()}, single thread; {listed} package files verified against SHA256SUMS")
    failed = []

    def steps(*jobs):
        running = [
            (what, subprocess.Popen(
                [sys.executable, "-B", *args],
                cwd=target,
                env=clean_environment(),
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
            ))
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

    if steps(("tests and numbers", ["build_fixtures.py", "out"]), ("the same a second time", ["build_fixtures.py", "again"])):
        verdict(
            "both runs give identical bytes",
            [n for n in ("fixtures.json", "TESTS.txt", "PAPER_KEYS.txt") if sha256(os.path.join(target, "out", n)) != sha256(os.path.join(target, "again", n))],
            "3 files byte-identical",
        )
        mine = os.path.join(target, "out", "fixtures.json")
        theirs = os.path.join(HERE, "published", "fixtures.json")
        with open(mine, encoding="utf-8") as f:
            new = json.load(f)
        with open(theirs, encoding="utf-8") as f:
            old = json.load(f)
        untagged = []
        tags = count_tags(new, untagged=untagged)
        verdict(
            "every numeric component carries a provenance tag",
            [f"{len(untagged)} untagged numeric components"] if untagged else [],
            f"{sum(tags.values())} tagged, 0 untagged (" + ", ".join(f"{n} {t}" for t, n in sorted(tags.items())) + ")",
        )
        verdict(
            "regenerated numbers match published fixtures",
            differences(new, old),
            f"{sum(tags.values())} numbers (" + ", ".join(f"{n} {t}" for t, n in sorted(tags.items())) + ")"
            + ("; observed byte-for-byte identical (toleranced comparison also passes)" if sha256(mine) == sha256(theirs) else "; every number agrees within tolerance"),
        )
        verdict(
            "regenerated TESTS.txt and PAPER_KEYS.txt match published copies",
            [n for n in ("TESTS.txt", "PAPER_KEYS.txt") if sha256(os.path.join(target, "out", n)) != sha256(os.path.join(HERE, "published", n))],
            "2 files byte-identical",
        )
        if steps(("tables (CSV)", ["make_tables.py", "out", os.path.join("out", "tables")])):
            steps(("figures (SVG)", ["make_figures.py", os.path.join("out", "tables"), os.path.join("out", "figures")]))
        jobs = [
            ("independent second-route verification", [os.path.join("tests", "test_independent.py")]),
            ("adversarial engine and wrong-rule mutation tests", [os.path.join("tests", "test_programs.py")]),
            ("adversarial manuscript and README mutation tests", [os.path.join("tests", "test_check_paper.py")]),
            ("reproduction gate refusal tests", [os.path.join("tests", "test_reproduce.py")]),
        ]
        if paper:
            jobs.append(("manuscript check (check_paper.py)", ["check_paper.py", "--paper", os.path.join("paper", "main.tex"), "--numbers", os.path.join("out", "fixtures.json"), "--map", "paper_map.json"]))
        steps(*jobs)
        if not paper:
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
