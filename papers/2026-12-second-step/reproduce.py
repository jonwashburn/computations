"""Create a fresh, external copy and regenerate all numerical results."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

if not __debug__ or os.environ.get("PYTHONOPTIMIZE") not in (None, "", "0"):
    raise SystemExit("Optimized Python can suppress checks. Please remove -O and PYTHONOPTIMIZE.")
ROOT = Path(__file__).resolve().parent
SOURCES = ("model.py", "main.tex", "check_paper.py", "tests/test_release.py")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_tree():
    index = {}
    for line in (ROOT/"SHA256SUMS").read_text().splitlines():
        hexd, rel = line.split("  ", 1)
        file = ROOT / rel
        if (not file.is_file() or file.is_symlink() or rel in index
                or ROOT not in file.resolve().parents or digest(file) != hexd):
            raise ValueError("Missing, duplicated or changed file: "+rel)
        index[rel] = hexd
    files = set()
    for file in ROOT.rglob("*"):
        rel = file.relative_to(ROOT)
        if file.is_symlink():
            raise ValueError("Unexpected symbolic link: "+str(rel))
        if file.is_file() and str(rel) != "SHA256SUMS" and "__pycache__" not in rel.parts:
            files.add(rel.as_posix())
    if files != set(index) or not set(SOURCES).issubset(files):
        raise ValueError("Unlisted files or incomplete manifest")
    return index


def fresh(destination):
    out = Path(destination).expanduser()
    if out.is_symlink() or out.exists():
        raise ValueError("Output must be new. No reuse of earlier calculations.")
    out = out.resolve()
    boundary = next((p for p in (ROOT, *ROOT.parents) if (p/".git").exists()), ROOT)
    if boundary == out or boundary in out.parents or any((p/".git").exists() for p in out.parents):
        raise ValueError("Choose a new directory outside a repository")
    index = verify_tree()
    out.mkdir(mode=0o700, exist_ok=False)
    (out/"tests").mkdir()
    for rel in SOURCES:
        shutil.copyfile(ROOT/rel, out/rel)
        if digest(out/rel) != index[rel]:
            raise ValueError("Source changed during copy")
    env = dict(PATH=os.defpath, PYTHONHASHSEED="0", LC_ALL="C", PYTHONUTF8="1", TZ="UTC",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", BLIS_NUM_THREADS="1", NUMEXPR_NUM_THREADS="1")
    def run(*args):
        subprocess.run([sys.executable, "-B", "-S", *args], cwd=out, env=env, check=True)
    run("check_paper.py")
    run("-m", "unittest", "discover", "-s", "tests", "-v")
    print("[Calculated] Reproduced in", out)
    for path in sorted(out.iterdir()):
        if path.suffix in (".json", ".csv"):
            print("[Calculated]", digest(path), path.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-scratch", metavar="NEW_DIRECTORY", required=True)
    fresh(parser.parse_args().from_scratch)
