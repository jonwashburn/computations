"""One-command from-scratch offline reproduction script.

Usage:
    python3 reproduce.py --from-scratch /tmp/exchange-clocks-verify

Steps:
1. Verify every distributed file against SHA256SUMS (refusing symlinks or escapes).
2. Copy only source inputs (no cached outputs) into the fresh directory outside this repo.
3. Recompute model/results.json and model/fixtures.json offline from the bundled raw
   CC BY 4.0 Chou et al. CSVs and digitized figure inputs, comparing every entry using
   scale-sensitive relative tolerance.
4. Run check_paper.py to compare all marked manuscript tables, directed inequalities,
   displayed formulas, and TikZ plot coordinates against the freshly recomputed model.
5. Run the unit and adversarial mutation test suite and compare against model/TESTS.txt.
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
    raise SystemExit("Run without Python optimization (-O / PYTHONOPTIMIZE): assertions must stay active.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")

ROOT = Path(__file__).resolve().parent
INPUTS = (
    "main.tex",
    "check_paper.py",
    "model/engine.py",
    "model/results.py",
    "tests/test_model.py",
    "tests/test_mutations.py",
    "data/chou2024/README.md",
    "data/chou2024/ExtendedDataFig3_ramsey_short_time.csv",
    "data/chou2024/ExtendedDataFig3_ramsey_short_time_phases.csv",
    "data/brandl2016_fig18_digitized.json",
    "data/schug2014_fig10_digitized.json",
)
OUTPUTS = ("results.json", "fixtures.json")


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_manifest() -> dict[str, str]:
    listed: dict[str, str] = {}
    sums_path = ROOT / "SHA256SUMS"
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        value, name = line.split("  ", 1)
        path = ROOT / name
        if name in listed or path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Invalid SHA256SUMS entry: {name}")
        if not path.is_file():
            raise SystemExit(f"Missing file listed in SHA256SUMS: {name}")
        if digest(path) != value:
            raise SystemExit(f"SHA-256 mismatch for {name}")
        listed[name] = value
    required = {*INPUTS, *(f"model/{x}" for x in OUTPUTS), "model/TESTS.txt"}
    absent = required - listed.keys()
    if absent:
        raise SystemExit(f"SHA256SUMS omits required files: {sorted(absent)}")
    # Exhaustively check that every distributed regular file in ROOT is covered by SHA256SUMS
    present_files = {
        p.relative_to(ROOT).as_posix()
        for p in ROOT.rglob("*")
        if p.is_file() and p.name != "SHA256SUMS" and "__pycache__" not in p.parts and p.name != ".DS_Store"
    }
    unhashed = present_files - listed.keys()
    if unhashed:
        raise SystemExit(f"Distribution contains files missing from SHA256SUMS: {sorted(unhashed)}")
    return listed


def compare_tree(new, old, where: str = "$") -> int:
    if isinstance(new, dict) and isinstance(old, dict) and new.keys() == old.keys():
        return sum(compare_tree(new[k], old[k], f"{where}.{k}") for k in new)
    if isinstance(new, list) and isinstance(old, list) and len(new) == len(old):
        return sum(compare_tree(a, b, f"{where}[{i}]") for i, (a, b) in enumerate(zip(new, old)))
    number = (int, float)
    if isinstance(new, number) and isinstance(old, number) and not isinstance(new, bool) and not isinstance(old, bool):
        # Use pure relative tolerance for nonzero physical values (so 1e-28 scales are
        # strictly checked to 9 significant figures); allow tiny abs_tol only for error residuals near 0.
        if "err" in where or (new == 0.0 and old == 0.0):
            if math.isclose(new, old, rel_tol=1e-9, abs_tol=1e-13):
                return 1
        elif math.isclose(new, old, rel_tol=1e-9, abs_tol=0.0):
            return 1
    elif type(new) is type(old) and new == old:
        return 1
    raise SystemExit(f"Recomputed value differs at {where}: {new!r} != {old!r}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from-scratch", type=Path, required=True, metavar="NEW_DIRECTORY")
    out = parser.parse_args().from_scratch.resolve()
    if out.exists() or out.is_relative_to(ROOT):
        parser.error("Choose a new directory that does not already exist and lies outside this package.")

    listed = verify_manifest()
    print(f"[Calculated] {len(listed)} files verified against SHA256SUMS.")

    for name in INPUTS:
        dest = out / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, dest)
        if digest(dest) != listed[name]:
            raise SystemExit(f"Copy integrity failed for {name}")

    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(
        PYTHONHASHSEED="0",
        PYTHONDONTWRITEBYTECODE="1",
        OPENBLAS_NUM_THREADS="1",
        OMP_NUM_THREADS="1",
        MKL_NUM_THREADS="1",
    )

    def run(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, "-B", *args], cwd=out, env=env, check=True, text=True, capture_output=True)

    run("model/results.py", "model", "data")
    total = sum(
        compare_tree(
            json.loads((out / "model" / x).read_text(encoding="utf-8")),
            json.loads((ROOT / "model" / x).read_text(encoding="utf-8")),
            x,
        )
        for x in OUTPUTS
    )
    print(f"[Calculated] {total} recomputed JSON entries match stored model outputs.")
    print(run("check_paper.py").stdout, end="")

    passed_lines: list[str] = []
    for mod in ("test_model", "test_mutations"):
        done = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "-v", f"tests/{mod}.py"],
            cwd=out,
            env=env,
            text=True,
            capture_output=True,
        )
        if done.returncode != 0:
            raise SystemExit(done.stderr)
        passed_lines.extend(
            f"{mod}.{name} ... ok"
            for name in re.findall(r"^(test_\w+) \(.*\.\.\. ok$", done.stderr, re.M)
        )

    report = "\n".join(sorted(passed_lines)) + f"\n\n{len(passed_lines)} tests passed\n"
    (out / "model" / "TESTS.txt").write_text(report, encoding="utf-8")
    stored = (ROOT / "model" / "TESTS.txt").read_text(encoding="utf-8")
    if report != stored:
        raise SystemExit("Test report differs from stored model/TESTS.txt")
    print(f"[Calculated] {len(passed_lines)} unit and adversarial mutation tests passed.")

    res = json.loads((out / "model" / "results.json").read_text(encoding="utf-8"))
    for note in res["[Assumed]"]:
        print("[Assumed]", note)


if __name__ == "__main__":
    main()
