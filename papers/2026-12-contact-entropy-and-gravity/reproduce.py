"""Recompute everything in a new directory. Standard library only, no network.

    python3 reproduce.py --from-scratch /tmp/contact-entropy-results

1. Compare every file with SHA256SUMS.
2. Copy the inputs to the new directory. The stored results are left behind.
3. Recompute the tables and the web page data and compare them with the stored files.
4. Compare each printed number and plotted point in main.tex with the new results.
5. Run the tests, including the deliberate errors.
"""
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
    raise SystemExit("Run without Python optimization: the tests use assertions.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")

ROOT = Path(__file__).resolve().parent
INPUTS = ("main.tex", "check_paper.py", "reproduce.py", "model/engine.py", "model/results.py", "tests/test_model.py", "tests/test_mutations.py")
OUTPUTS = ("results.json", "fixtures.json")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest():
    listed = {}
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        value, name = line.split("  ", 1)
        path = ROOT / name
        if name in listed or path.is_symlink() or not path.resolve().is_relative_to(ROOT):
            raise SystemExit(f"Bad entry in SHA256SUMS: {name}")
        if digest(path) != value:
            raise SystemExit(f"Changed file: {name}")
        listed[name] = value
    absent = {*INPUTS, *(f"model/{x}" for x in OUTPUTS), "model/TESTS.txt"} - listed.keys()
    if absent:
        raise SystemExit(f"SHA256SUMS does not list {sorted(absent)}")
    return listed


def compare(new, old, where="$", small=1e-12):
    """Numbers may differ in the last digits between math libraries. Everything else must agree exactly.

    Values in laboratory units get a relative tolerance only, because some of them are far below 1e-12.
    """
    if isinstance(new, dict) and isinstance(old, dict) and new.keys() == old.keys():
        return sum(compare(new[k], old[k], f"{where}.{k}", 0.0 if k in ("laboratory", "constants") else small) for k in new)
    if isinstance(new, list) and isinstance(old, list) and len(new) == len(old):
        return sum(compare(a, b, f"{where}[{i}]", small) for i, (a, b) in enumerate(zip(new, old)))
    number = (int, float)
    if isinstance(new, number) and isinstance(old, number) and not isinstance(new, bool) and not isinstance(old, bool):
        if math.isclose(new, old, rel_tol=1e-11, abs_tol=small):
            return 1
    elif type(new) is type(old) and new == old:
        return 1
    raise SystemExit(f"Recomputed value differs at {where}: {new!r} against {old!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from-scratch", type=Path, required=True, metavar="NEW_DIRECTORY")
    out = parser.parse_args().from_scratch.resolve()
    if out.exists() or out.is_relative_to(ROOT):
        parser.error("choose a directory that does not exist, outside this folder")
    listed = manifest()
    print(f"{len(listed)} files match SHA256SUMS")
    for name in INPUTS:
        (out / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, out / name)
        if digest(out / name) != listed[name]:
            raise SystemExit(f"Copy differs: {name}")

    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *args: subprocess.run([sys.executable, "-B", *args], cwd=out, env=env, check=True, text=True, capture_output=True)
    run("model/results.py", "model")
    total = sum(compare(json.loads((out / "model" / x).read_text()), json.loads((ROOT / "model" / x).read_text()), x) for x in OUTPUTS)
    print(f"{total} recomputed entries agree with the stored results")
    print(run("check_paper.py").stdout, end="")

    lines = []
    for name in ("test_model", "test_mutations"):
        done = subprocess.run([sys.executable, "-B", "-m", "unittest", "-v", f"tests/{name}.py"], cwd=out, env=env, text=True, capture_output=True)
        if done.returncode:
            raise SystemExit(done.stderr)
        lines += [f"{name}.{a} ... ok" for a in re.findall(r"^(test_\w+) \(.*\.\.\. ok$", done.stderr, re.M)]
    report = "\n".join(sorted(lines)) + f"\n\n{len(lines)} tests passed\n"
    (out / "model" / "TESTS.txt").write_text(report)
    stored = ROOT / "model" / "TESTS.txt"
    if report != stored.read_text():
        raise SystemExit("The list of passing tests differs from model/TESTS.txt")
    print(f"{len(lines)} tests passed")
    for text in json.loads((out / "model" / "results.json").read_text())["[Assumed]"]:
        print("[Assumed]", text)


if __name__ == "__main__":
    main()
