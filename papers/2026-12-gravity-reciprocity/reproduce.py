"""Create a fresh, isolated set of verified calculation outputs. No network or external packages."""
import argparse
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path


def guard() -> None:
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit("Use ordinary Python with PYTHONOPTIMIZE unset (no -O).")
    if sys.version_info < (3, 10):
        raise SystemExit("Python 3.10 or later required.")


guard()
ROOT = Path(__file__).resolve().parent
PAPER_NAMES = (
    "TwoPressureTestsForGravity",
    "NineLightDirections",
    "TenLightTrialsForGravity",
    "FiveExchangeResponsesForGravity",
    "SignOfGravityFromCyclicWork",
    "WaveAfterTheSourceStops",
)
PROGRAMS = {
    "reproduce.py",
    "verify_part1.py",
    "verify_part2.py",
    "check_paper.py",
    "tests/test_lock.py",
}
PAPERS = {f"papers/{name}/main.tex" for name in PAPER_NAMES}
SOURCES = PROGRAMS | PAPERS
SINGLE = {
    name: "1"
    for name in (
        "OMP_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS",
        "NUMEXPR_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "BLIS_NUM_THREADS",
    )
}
SINGLE.update({"PYTHONDONTWRITEBYTECODE": "1", "PYTHONHASHSEED": "0", "LC_ALL": "C", "TZ": "UTC"})


def verify_manifest() -> set[str]:
    manifest = ROOT / "SHA256SUMS"
    if not manifest.is_file() or manifest.is_symlink():
        raise ValueError("Missing SHA256SUMS")
    seen: set[str] = set()
    for entry in manifest.read_text(encoding="utf-8").splitlines():
        if not entry.strip():
            continue
        digest, name = entry.split("  ", 1)
        path = ROOT / name
        if (
            name in seen
            or path.is_symlink()
            or not path.is_file()
            or path.resolve() != path
            or not path.is_relative_to(ROOT)
            or path.relative_to(ROOT).as_posix() != name
            or hashlib.sha256(path.read_bytes()).hexdigest() != digest
        ):
            raise ValueError("Incorrect or repeated manifest entry: " + name)
        seen.add(name)
    if not SOURCES <= seen:
        raise ValueError("Incomplete source manifest")
    return seen


def repository_root() -> Path:
    for folder in (ROOT, *ROOT.parents):
        if (folder / ".git").exists():
            return folder
    if ROOT.parent.name == "papers" and ROOT.name.startswith("2026-12-gravity"):
        return ROOT.parent.parent
    return ROOT


def start(path: Path) -> None:
    verify_manifest()
    raw = path.expanduser().absolute()
    if raw.is_symlink() or raw.exists() or raw.resolve().is_relative_to(repository_root()):
        raise ValueError("Choose a new directory outside the repository.")
    out = raw.resolve()
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    code = out / "source"
    for name in sorted(SOURCES):
        target = code / name
        target.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(ROOT / name, target)
    for name in SOURCES:
        if (code / name).read_bytes() != (ROOT / name).read_bytes():
            raise ValueError("Copy mismatch: " + name)

    env = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    env.update(SINGLE)
    cmd = [sys.executable, "-B", "-s"]

    def run(*args: str) -> None:
        subprocess.run(cmd + list(args), cwd=code, env=env, check=True)

    run("-c", "from reproduce import generate; generate()")
    run("check_paper.py", "../csv")
    run("-m", "unittest", "discover", "-s", "tests", "-p", "test_*.py", "-v")

    csv_paths = sorted((out / "csv").glob("*.csv"))
    with (out / "RESULTS.sha256").open("x", encoding="utf-8") as f:
        for item in csv_paths:
            print(f"{hashlib.sha256(item.read_bytes()).hexdigest()}  csv/{item.name}", file=f)
    print(f"[Calculated] {len(csv_paths)} CSV files verified and hashed in {out}")


def generate() -> None:
    from check_paper import calculate_all, csv_bytes

    if any(os.environ.get(k) != v for k, v in SINGLE.items()):
        raise ValueError("Use reproduce.py --from-scratch <NEW-DIRECTORY>")
    folder = ROOT.parent / "csv"
    folder.mkdir(exist_ok=False)
    for key, table in sorted(calculate_all().items()):
        with (folder / f"{key}.csv").open("xb") as f:
            f.write(csv_bytes(table))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--from-scratch", type=Path, required=True, metavar="NEW-DIRECTORY")
    start(parser.parse_args().from_scratch)
