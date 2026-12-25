#!/usr/bin/env python3
"""Reproduce the numerical content of The Invisible History in a new directory."""
import os
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Use Python without -O or PYTHONOPTIMIZE.")

import argparse
import hashlib
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCES = ("encounters.py", "tables.py", "check_paper.py", "main.tex", "tests/test_paper.py",
           "referee/verify_scope.py")
DISTRIBUTED = ("generated/bound.csv", "generated/orbit.csv", "generated/results.json",
               "generated/snapshots.csv", "generated/waits.csv")
THREADS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS")


def manifest(directory):
    """Verify the distributed files. Do not trust filenames outside this folder."""
    entries = {}
    sums = directory / "SHA256SUMS"
    if not sums.is_file() or sums.is_symlink():
        raise ValueError("A regular SHA256SUMS file is required.")
    for line in sums.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64}) [ *](.+)", line)
        if not match:
            raise ValueError("Invalid SHA256SUMS entry.")
        digest, name = match.groups()
        rel = Path(name)
        path = directory / rel
        if (rel.is_absolute() or ".." in rel.parts or path.resolve() != path
                or not path.is_file() or path == sums or rel.as_posix() in entries):
            raise ValueError(f"Invalid or duplicate input path {name!r}.")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"SHA256SUMS mismatch for {name}.")
        entries[rel.as_posix()] = digest
    for name in (*SOURCES, "reproduce.py", "LICENSE", "README.md", "requirements.txt", *DISTRIBUTED):
        if name not in entries:
            raise ValueError(f"Missing SHA256SUMS entry for {name}.")
    return entries


def fresh_path(path):
    """Exclude the source folder and its enclosing repository, even via symlinks."""
    root = HERE.parent.parent if HERE.parent.name == "papers" else HERE
    for parent in (HERE, *HERE.parents):
        if (parent / ".git").exists():
            root = parent
            break
    if path.is_symlink():
        raise ValueError("A symbolic link is not a fresh directory.")
    dest = path.resolve()
    if dest == root or root in dest.parents:
        raise ValueError("Choose a fresh directory outside the repository.")
    if dest.exists():
        raise ValueError("Output already exists. Choose a new directory.")
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-scratch", type=Path, required=True, metavar="NEW_DIR")
    args = parser.parse_args()
    out = fresh_path(args.from_scratch)
    hashes = manifest(HERE)
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    (out / "tests").mkdir()
    (out / "referee").mkdir()
    for name in SOURCES:
        data = (HERE / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != hashes[name]:
            raise ValueError(f"Input changed during copy of {name}.")
        with (out / name).open("xb") as handle:
            handle.write(data)

    # Isolated Python excludes site packages, user modules and import paths.
    # There are no random draws or order-dependent reductions.
    env = {"PATH": os.defpath, "LC_ALL": "C", "TZ": "UTC", **dict.fromkeys(THREADS, "1")}
    python = [sys.executable, "-I", "-S", "-B"]
    subprocess.run([*python, "tests/test_paper.py"], cwd=out, env=env, check=True)
    subprocess.run([*python, "referee/verify_scope.py"], cwd=out, env=env, check=True)
    subprocess.run([*python, "check_paper.py", "--write", "--verify-data", str(HERE / "generated")], cwd=out, env=env, check=True)
    print(f"[Calculated] Fresh calculations and manuscript comparisons passed in {out}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Reproduction failed. {exc}") from exc
