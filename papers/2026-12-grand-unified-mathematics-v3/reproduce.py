"""Run the full reproduction in a new directory with no third-party imports."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Run without optimization and unset PYTHONOPTIMIZE.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or newer is required.")

ROOT = Path(__file__).resolve().parent
INPUTS = ("main.tex", "arithmetic.py", "finite.py", "triangle.py",
          "check_paper.py", "tests/test_checker.py")
RELEASE = INPUTS + ("README.md", "LICENSE", "requirements.txt", "reproduce.py")


def checked_files():
    manifest = (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    files = {}
    for line in manifest:
        digest, name = line.split("  ", 1)
        if name not in RELEASE or name in files:
            raise ValueError(f"Unexpected manifest entry for {name}")
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Missing regular file {name}")
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch for {name}")
        files[name] = raw
    if set(RELEASE) != set(files):
        raise ValueError("Incomplete manifest")
    return files


def fresh_directory(path):
    target = path.expanduser().resolve()
    if path.expanduser().is_symlink() or target.exists():
        raise ValueError("Choose a new, nonexistent output directory")
    repo = next((p for p in (ROOT, *ROOT.parents) if (p / ".git").exists()), ROOT)
    if target.is_relative_to(repo):
        raise ValueError("The output directory must be outside this repository")
    target.mkdir(mode=0o700)
    return target


def run(path):
    files = checked_files()
    target = fresh_directory(path)
    (target / "tests").mkdir()
    for name in INPUTS:
        with (target / name).open("xb") as handle:
            handle.write(files[name])
    # The worker imports only the copied sources and the Python standard library.
    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(PYTHONHASHSEED="0", PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1",
               OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", BLIS_NUM_THREADS="1")
    cmd = [sys.executable, "-B", "-S"]
    report = subprocess.check_output(cmd + ["check_paper.py"], cwd=target, env=env)
    subprocess.run(cmd + ["-m", "unittest", "discover", "-f", "-s", "tests"],
                   check=True, cwd=target, env=env)
    with (target / "results.md").open("xb") as f:
        f.write(report)
    print(f"[Calculated] All tables and numerical comparisons passed. See {target / 'results.md'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-scratch", required=True, type=Path, metavar="NEW_DIRECTORY")
    try:
        run(parser.parse_args().from_scratch)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Reproduction failed. {exc}")
