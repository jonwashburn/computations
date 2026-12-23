"""Reproduce the numerical illustrations from the distributed sources in a new directory."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


BASE = Path(__file__).resolve().parent
VERSION = (3, 10, 12)
RUN_FILES = {"main.tex", "physics.py", "check_paper.py", "reproduce.py", "tests/test_companion.py",
          "spinor.py", "window.py", "tests/test_spinor.py", "tests/test_window.py"}
REQUIRED = RUN_FILES | {"LICENSE", "README.md", "requirements.txt"}
REPORT = re.compile(r"referee/[A-Za-z0-9_-][A-Za-z0-9_.-]*\.(?:txt|md)")
FILES = "SHA256SUMS"


def need(condition, message):
    if not condition:
        raise ValueError(message)


def version():
    need(__debug__ and not sys.flags.optimize and "PYTHONOPTIMIZE" not in os.environ,
         "optimized Python or PYTHONOPTIMIZE is not permitted")
    need(sys.implementation.name == "cpython" and sys.version_info[:3] == VERSION,
         "use the pinned CPython 3.10.12 interpreter")


def payload(root):
    """Read each regular file once. No intermediate, symlink, hidden or foreign path."""
    contents = {}
    for path in root.iterdir():
        mode = path.lstat().st_mode
        if path.name in {"tests", "referee"}:
            need(stat.S_ISDIR(mode), f"expected directory {path.name}")
            items = list(path.iterdir())
            need(items, f"empty directory {path.name}")
        else:
            items = [path]
        for item in items:
            name = item.relative_to(root).as_posix()
            need(name in REQUIRED or name == FILES or REPORT.fullmatch(name),
                 f"unexpected file or cache {name}")
            need(stat.S_ISREG(item.lstat().st_mode), f"expected a regular file {name}")
            contents[name] = item.read_bytes()
    need(REQUIRED <= contents.keys(), "incomplete source set")
    return contents


def validate(contents):
    manifest = contents.get(FILES, b"").decode("ascii")
    actual = {name: hashlib.sha256(body).hexdigest()
              for name, body in contents.items() if name != FILES}
    expected = {}
    for row in manifest.splitlines():
        h, sep, name = row.partition("  ")
        need(sep and re.fullmatch("[a-f0-9]{64}", h) and name not in expected,
             "malformed or repeated manifest row")
        expected[name] = h
    need(actual.keys() == expected.keys(), "manifest coverage mismatch")
    for name, h in actual.items():
        need(h == expected[name], f"SHA-256 mismatch in {name}")


def outside(dest, base):
    need(dest.name not in ("", ".", ".."), "use a new named output directory")
    parent = dest.parent.expanduser().resolve(strict=True)
    target = parent / dest.name
    need(not os.path.lexists(target), "the output path already exists")
    repository = base.parent.parent if base.parent.name == "papers" else base
    need(target != repository and repository not in target.parents,
         "the destination must be outside this repository")
    need(not any((p / ".git").exists() for p in target.parents),
         "the destination must be outside a Git checkout")
    return target


def reproduce(destination):
    version()
    files = payload(BASE)
    validate(files)
    target = outside(destination, BASE)
    target.mkdir(mode=0o700)
    src = target / "sources"
    src.mkdir()
    (src / "tests").mkdir()
    for name in sorted(RUN_FILES):
        with (src/name).open("xb") as stream:
            stream.write(files[name])
        need((src/name).read_bytes() == files[name], f"copy mismatch in {name}")
    # No installed Python packages or user configuration participate.
    env = {"PYTHONHASHSEED": "0", "PYTHONUTF8": "1", "TZ": "UTC", "LC_ALL": "C",
           "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
           "NUMEXPR_NUM_THREADS": "1", "VECLIB_MAXIMUM_THREADS": "1",
           "BLIS_NUM_THREADS": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    for args in (["check_paper.py", "--write", str(target/"results")],
                 ["-m", "unittest", "discover", "-s", "tests", "-f"]):
        subprocess.run([sys.executable, "-B", "-S", "-s", *args],
                       env=env, cwd=src, check=True)
    print("[Calculated] Reproduction complete.", target/"results")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-scratch", metavar="NEW-DIRECTORY", type=Path, required=True)
    try:
        reproduce(parser.parse_args().from_scratch)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Reproduction stopped. {exc}") from exc
