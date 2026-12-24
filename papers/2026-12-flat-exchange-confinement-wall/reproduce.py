"""Recompute every table, witness, fixture, and lockstep manuscript check from scratch.

Usage:
    python3 reproduce.py --from-scratch /tmp/confinement-wall-verify

Pure Python 3.10+ standard library only; zero network calls; refuses -O / PYTHONOPTIMIZE.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Refusing optimized Python run (-O / PYTHONOPTIMIZE): runtime assertions must remain active.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")

ROOT = Path(__file__).resolve().parent
INPUTS = (
    "main.tex",
    "reproduce.py",
    "check_paper.py",
    "model/engine.py",
    "model/results.py",
    "tests/test_model.py",
    "tests/test_mutations.py",
)
OUTPUTS = ("results.json", "fixtures.json")


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest() -> dict[str, str]:
    manifest_path = ROOT / "SHA256SUMS"
    if not manifest_path.is_file():
        raise SystemExit(f"Missing {manifest_path}")
    listed: dict[str, str] = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        target = ROOT / name
        if name in listed or target.is_symlink() or not target.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Invalid SHA256SUMS entry: {name}")
        if not target.is_file() or sha256_file(target) != digest:
            raise SystemExit(f"SHA256SUMS mismatch for {name}")
        listed[name] = digest
    required = {*INPUTS, *(f"model/{x}" for x in OUTPUTS), "model/TESTS.txt"}
    missing = required - listed.keys()
    if missing:
        raise SystemExit(f"SHA256SUMS missing entries: {sorted(missing)}")
    return listed


def compare_tree(new, old, path: str = "$") -> int:
    if isinstance(new, dict) and isinstance(old, dict) and new.keys() == old.keys():
        return sum(compare_tree(new[k], old[k], f"{path}.{k}") for k in new)
    if isinstance(new, list) and isinstance(old, list) and len(new) == len(old):
        return sum(compare_tree(a, b, f"{path}[{i}]") for i, (a, b) in enumerate(zip(new, old)))
    if type(new) is float and type(old) is float:
        if math.isclose(new, old, rel_tol=1e-9, abs_tol=1e-11):
            return 1
    elif type(new) is type(old) and new == old:
        return 1
    raise SystemExit(f"Recomputed value differs at {path}: {new!r} != {old!r}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from-scratch", type=Path, required=True, metavar="NEW_OUT_DIR")
    out = parser.parse_args().from_scratch.resolve()
    if out.exists() or out.is_relative_to(ROOT):
        parser.error("Choose a fresh directory that does not yet exist, outside this package.")

    listed = verify_manifest()
    print(f"[Calculated] Verified {len(listed)} files against SHA256SUMS.")

    for rel in INPUTS:
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / rel, dest)
        if sha256_file(dest) != listed[rel]:
            raise SystemExit(f"Copied input digest mismatch: {rel}")

    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(
        PYTHONHASHSEED="0",
        PYTHONDONTWRITEBYTECODE="1",
        OMP_NUM_THREADS="1",
        OPENBLAS_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
    )

    def run_py(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, "-B", *args],
            cwd=out,
            env=env,
            check=True,
            text=True,
            capture_output=True,
        )

    print(run_py("model/results.py", "model").stdout, end="")
    total_vals = sum(
        compare_tree(
            json.loads((out / "model" / name).read_text(encoding="utf-8")),
            json.loads((ROOT / "model" / name).read_text(encoding="utf-8")),
            name,
        )
        for name in OUTPUTS
    )
    print(f"[Calculated] {total_vals} recomputed entries match stored results.json and fixtures.json.")
    print(run_py("check_paper.py").stdout, end="")

    passed_lines: list[str] = []
    for mod in ("test_model", "test_mutations"):
        proc = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "-v", f"tests/{mod}.py"],
            cwd=out,
            env=env,
            text=True,
            capture_output=True,
        )
        if proc.returncode != 0:
            raise SystemExit(f"Test suite {mod} failed:\n{proc.stderr}")
        passed_lines += [f"{mod}.{t} ... ok" for t in re.findall(r"^(test_\w+) \(.*\.\.\. ok$", proc.stderr, re.M)]

    report = "\n".join(sorted(passed_lines)) + f"\n\n{len(passed_lines)} tests passed\n"
    (out / "model" / "TESTS.txt").write_text(report, encoding="utf-8")
    stored_tests = (ROOT / "model" / "TESTS.txt").read_text(encoding="utf-8")
    if report != stored_tests:
        raise SystemExit("Regenerated test report differs from stored model/TESTS.txt")
    print(f"[Calculated] {len(passed_lines)} unit and adversarial mutation tests passed.")

    res_obj = json.loads((out / "model" / "results.json").read_text(encoding="utf-8"))
    for note in res_obj["[Model input / derived bound]"]:
        print("[Model input / derived bound]", note)
    for note in res_obj["[Assumed]"]:
        print("[Assumed]", note)


if __name__ == "__main__":
    main()
