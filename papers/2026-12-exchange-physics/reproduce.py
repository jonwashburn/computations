"""Reproduce every numerical artifact in an empty, independent directory."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Run Python without -O or PYTHONOPTIMIZE.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or newer is required.")

ROOT = Path(__file__).resolve().parent
SOURCES = ("exchange.py", "check_paper.py", "reproduce.py", "tests/test_exchange.py", "main.tex")
FILES = SOURCES + ("README.md", "LICENSE", "requirements.txt")
TAG = "[Calculated]"
sys.dont_write_bytecode = True


def read_inputs(root):
    manifest = root / "SHA256SUMS"
    if manifest.is_symlink() or not manifest.is_file():
        raise ValueError("missing or linked SHA256SUMS")
    entries = {}
    for line in manifest.read_text(encoding="ascii").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match or match[2] in entries:
            raise ValueError("malformed or duplicate checksum entry")
        entries[match[2]] = match[1]
    if set(entries) != set(FILES):
        raise ValueError("checksum list does not match the distribution")
    if (root / "tests").is_symlink():
        raise ValueError("linked test directory")
    data = {}
    for name in FILES:
        path = root / name
        if not path.is_file() or path.is_symlink():
            raise ValueError("missing or linked source " + name)
        data[name] = path.read_bytes()
        if hashlib.sha256(data[name]).hexdigest() != entries[name]:
            raise ValueError("SHA-256 mismatch for " + name)
    return {name: data[name] for name in SOURCES}


def new_target(destination, root=ROOT):
    repo = next((p for p in (root, *root.parents) if (p / ".git").exists()), root)
    target = destination.expanduser().resolve()
    if target.is_relative_to(repo) or destination.is_symlink():
        raise ValueError("choose a new directory outside the source repository")
    target.mkdir(parents=True, exist_ok=False)
    return target


def main(destination):
    inputs = read_inputs(ROOT)
    target = new_target(destination)
    for name, data in inputs.items():
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
    env = {k: os.environ[k] for k in ("PATH", "SystemRoot", "WINDIR") if k in os.environ}
    env.update(PYTHONHASHSEED="0", PYTHONUTF8="1", PYTHONNOUSERSITE="1", TZ="UTC",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", NUMEXPR_NUM_THREADS="1", BLIS_NUM_THREADS="1")
    subprocess.run([sys.executable, "-B", "-S", "reproduce.py", "--generate"],
                   check=True, cwd=target, env=env)
    subprocess.run([sys.executable, "-B", "-S", "check_paper.py", "--results", "results"],
                   check=True, cwd=target, env=env)
    subprocess.run([sys.executable, "-B", "-S", "-m", "unittest", "discover", "-s", "tests"],
                   check=True, cwd=target, env=env)
    print(TAG, "Fresh outputs and adversarial tests passed in", target, flush=True)


def generate():
    from exchange import calculate
    from check_paper import check
    result, files = calculate()
    check((ROOT / "main.tex").read_text(encoding="utf-8"), result)
    output = ROOT / "results"
    output.mkdir(exist_ok=False)
    for name, text in files.items():
        with (output / name).open("xb") as f:
            f.write(text.encode("utf-8"))
    print(TAG, "Pair price", result["prices"]["price"], "and three-dimensional gain sums",
          result["prices"]["forward_3d"], result["prices"]["inverse_3d"])
    print(TAG, result["schedules"], "schedules,", result["histories"], "histories,",
          result["maps"], "maps,", result["ordered_comparisons"], "ordered comparisons,",
          result["regions"], "regional counts.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-scratch", type=Path, metavar="NEW_DIRECTORY")
    mode.add_argument("--generate", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    try:
        if args.generate:
            generate()
        else:
            main(args.from_scratch)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        raise SystemExit("Reproduction failed: " + str(error))
