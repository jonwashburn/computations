#!/usr/bin/env python3
"""
One-command hermetic reproduction for:
  Coherent Motion, Fundamental Clocks, and Storage-Ring Bounds

Usage:
  python3 reproduce.py --from-scratch <new-out-dir> [--paper path/to/main.tex]

Copies only source scripts (no cached intermediates) into a fresh directory
outside the package, regenerates fixtures.json from scratch using pure Python
stdlib, verifies deterministic hash match against reference fixtures, runs
check_paper.py (when main.tex is supplied or present), and runs the adversarial
mutation test suite (solver invariants always; manuscript mutations when
main.tex is available).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Refusing to run under -O / PYTHONOPTIMIZE; runtime assertions must stay active.")


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser(description="Hermetic from-scratch reproduction")
    ap.add_argument("--from-scratch", required=True, help="Fresh output directory outside package")
    ap.add_argument("--paper", default=None, help="Optional path to main.tex for lockstep verification")
    args = ap.parse_args()

    pkg = Path(__file__).resolve().parent
    out = Path(args.from_scratch).resolve()
    if out.exists():
        raise SystemExit(f"Refusing to reuse existing directory under --from-scratch: {out}")
    try:
        out.relative_to(pkg)
        raise SystemExit(f"Output directory must lie outside package: {out}")
    except ValueError:
        pass

    out.mkdir(parents=True)
    (out / "model").mkdir()
    (out / "tests").mkdir()

    # Copy ONLY clean source scripts (never cached fixtures.json or __pycache__)
    for rel in [
        "model/engine.py",
        "check_paper.py",
        "tests/test_adversarial.py",
    ]:
        src = pkg / rel
        if not src.is_file():
            raise SystemExit(f"Missing required source file: {src}")
        shutil.copy2(src, out / rel)

    optional_tests_txt = pkg / "model/TESTS.txt"
    if optional_tests_txt.is_file():
        shutil.copy2(optional_tests_txt, out / "model/TESTS.txt")

    paper_src = Path(args.paper).resolve() if args.paper else (pkg / "main.tex")
    if not paper_src.is_file() and args.paper is None:
        sibling = pkg.parent / "paper" / "main.tex"
        if sibling.is_file():
            paper_src = sibling
    has_paper = paper_src.is_file()
    if args.paper and not has_paper:
        raise SystemExit(f"Supplied --paper file does not exist: {paper_src}")
    if has_paper:
        shutil.copy2(paper_src, out / "main.tex")

    env = dict(os.environ)
    env.pop("PYTHONOPTIMIZE", None)
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["PYTHONHASHSEED"] = "0"

    print(f"[1/4] Generating fixtures.json from scratch in {out} ...")
    subprocess.run([sys.executable, str(out / "model/engine.py"), str(out / "model/fixtures.json")], cwd=out, env=env, check=True)
    new_sha = sha256_file(out / "model/fixtures.json")

    ref_fix = pkg / "model/fixtures.json"
    if ref_fix.is_file():
        ref_sha = sha256_file(ref_fix)
        print(f"[2/4] Comparing regenerated fixtures.json SHA-256: {new_sha}")
        if new_sha != ref_sha:
            raise SystemExit(f"Determinism mismatch: {new_sha} != {ref_sha}")
        print("      EXACT SHA-256 MATCH against reference fixtures.json.")
    else:
        print(f"[2/4] Generated fresh fixtures.json (sha256={new_sha}).")

    if has_paper:
        print("[3/4] Running automated LaTeX-to-code consistency checker (check_paper.py) ...")
        subprocess.run(
            [sys.executable, str(out / "check_paper.py"), str(out / "main.tex"), str(out / "model/fixtures.json")],
            cwd=out,
            env=env,
            check=True,
        )
    else:
        print("[3/4] No main.tex supplied; skipping manuscript consistency check.")

    print("[4/4] Running adversarial mutation test suite ...")
    subprocess.run(
        [sys.executable, str(out / "tests/test_adversarial.py"), str(out)],
        cwd=out,
        env=env,
        check=True,
    )
    print(f"ALL HERMETIC FROM-SCRATCH CHECKS PASSED in {out}")


if __name__ == "__main__":
    main()
