"""Rebuild every number behind the paper in a new directory, then test it.

    python3 -B reproduce.py --from-scratch /tmp/two-atom-run

The run verifies the distributed files, copies the sources, computes all tables and
curves again without reading the stored results, compares the two, compares the paper
and the README with the fresh results and runs both test files.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
SOURCES = ("main.tex", "README.md", "check_paper.py", "reproduce.py", "model/engine.py",
           "model/fixtures.py", "tests/test_engine.py", "tests/test_guards.py")
STORED = "model/fixtures.json"
OTHERS = ("LICENSE", "requirements.txt", "model/TESTS.txt", STORED)
REPORT = re.compile(r"referee/[A-Za-z0-9_-]+\.md")
MANIFEST = "SHA256SUMS"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def read_package(root):
    """every distributed file, and nothing else"""
    files = {}
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root).as_posix()
        if "__pycache__" in path.parts:
            continue                    # never copied, so never used
        need(not path.is_symlink(), f"unexpected link {name}")
        if path.is_dir():
            need(name in ("model", "tests", "referee"), f"unexpected directory {name}")
            continue
        need(name in SOURCES or name in OTHERS or name == MANIFEST or REPORT.fullmatch(name),
             f"unexpected file or cache {name}")
        files[name] = path.read_bytes()
    missing = set(SOURCES + OTHERS + (MANIFEST,)) - set(files)
    need(not missing, f"missing files {sorted(missing)}")
    return files


def verify(files):
    listed = {}
    for row in files[MANIFEST].decode("ascii").splitlines():
        digest, gap, name = row.partition("  ")
        need(gap and re.fullmatch("[a-f0-9]{64}", digest) and name not in listed, "malformed manifest")
        listed[name] = digest
    need(set(listed) == set(files) - {MANIFEST}, "the manifest does not list every file")
    for name, digest in listed.items():
        need(hashlib.sha256(files[name]).hexdigest() == digest, f"digest mismatch in {name}")


def compare(stored, fresh, path=""):
    """the largest difference between two nested results, relative above size one"""
    need(type(stored) is type(fresh) or {type(stored), type(fresh)} == {int, float},
         f"different kinds at {path}")
    if isinstance(stored, dict):
        need(stored.keys() == fresh.keys(), f"different entries at {path}")
        return max((compare(stored[k], fresh[k], f"{path}.{k}") for k in stored), default=0.0)
    if isinstance(stored, list):
        need(len(stored) == len(fresh), f"different lengths at {path}")
        return max((compare(a, b, f"{path}[{i}]") for i, (a, b) in enumerate(zip(stored, fresh))),
                   default=0.0)
    if isinstance(stored, str):
        need(stored == fresh, f"different text at {path}")
        return 0.0
    gap = abs(stored - fresh) / max(1.0, abs(stored))
    need(gap < 1e-9, f"{path} changed from {stored} to {fresh}")
    return gap


def run(target):
    need(not sys.flags.optimize and "PYTHONOPTIMIZE" not in os.environ, "run without optimization")
    need(sys.version_info >= (3, 10), "use Python 3.10 or later")
    files = read_package(BASE)
    verify(files)
    target = target.expanduser().absolute()
    need(not target.exists(), "the output directory already exists")
    need(BASE != target and BASE not in target.parents, "choose a directory outside this package")
    source = target / "sources"
    for name in SOURCES:
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(files[name])
    env = {"PATH": os.environ.get("PATH", ""), "PYTHONHASHSEED": "0", "PYTHONUTF8": "1",
           "PYTHONDONTWRITEBYTECODE": "1", "LC_ALL": "C", "TZ": "UTC"}

    def call(*args):
        return subprocess.Popen([sys.executable, "-B", "-s", *args], cwd=source, env=env)

    print("[Calculated] computing all tables and curves", flush=True)
    fresh = source / STORED
    need(call("model/fixtures.py", str(fresh)).wait() == 0, "the calculation stopped")
    data = json.loads(fresh.read_text(encoding="utf-8"))
    gap = compare(json.loads(files[STORED]), data)
    print(f"[Calculated] stored and fresh results agree, largest difference {gap:.1e}", flush=True)
    jobs = [call("check_paper.py", "--data", str(fresh)),
            call("-m", "unittest", "tests/test_engine.py"),
            call("-m", "unittest", "tests/test_guards.py")]
    codes = [job.wait() for job in jobs]
    need(codes == [0, 0, 0], f"a comparison or test failed {codes}")
    print("[Calculated] reproduction complete in", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--from-scratch", metavar="NEW-DIRECTORY", type=Path, required=True)
    try:
        run(parser.parse_args().from_scratch)
    except (ValueError, OSError) as exc:
        raise SystemExit(f"Reproduction stopped. {exc}") from exc
