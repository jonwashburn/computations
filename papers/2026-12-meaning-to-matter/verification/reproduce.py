"""Run with python3 -I -B verification/reproduce.py --from-scratch NEW_DIRECTORY."""
import os
import sys

if sys.flags.optimize or "PYTHONOPTIMIZE" in os.environ:
    raise SystemExit("Refusing optimized execution or PYTHONOPTIMIZE.")

from pathlib import Path
import hashlib
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCES = ("model.py", "render.py", "article.tex.in", "check_paper.py",
           "reproduce.py", "check_redlines.py", "tests/test_suite.py",
           "requirements.txt", "LICENSE", "README.md")
GENERATED = ("fixtures.json", "fading.csv", "response.csv")
INPUTS = ["verification/"+n for n in SOURCES]+["paper/main.tex"]
FILES = sorted(INPUTS+["verification/"+n for n in GENERATED])
MANIFEST = "verification/SHA256SUMS"


def environment():
    env = {"LC_ALL":"C", "TZ":"UTC", "PYTHONHASHSEED":"0", "PYTHONUTF8":"1",
           "PYTHONDONTWRITEBYTECODE":"1", "PYTHONNOUSERSITE":"1"}
    for k in ("OMP", "MKL", "OPENBLAS", "NUMEXPR", "BLIS", "VECLIB"):
        env[k+"_NUM_THREADS"] = "1"
    env["VECLIB_MAXIMUM_THREADS"] = "1"
    return env


def inventory(root, names):
    out = []
    for name in sorted(names):
        path = root/name
        if path.is_symlink() or not path.is_file():
            raise ValueError("missing or linked "+name)
        out.append(hashlib.sha256(path.read_bytes()).hexdigest()+"  "+name+"\n")
    return "".join(out).encode("ascii")


def verify(root):
    for part in ("paper", "verification", "verification/tests"):
        if (root/part).is_symlink() or not (root/part).is_dir():
            raise ValueError("expected directory "+part)
    paths = {p.relative_to(root).as_posix() for p in (root/"verification").rglob("*")}
    if paths != set(FILES[1:]) | {MANIFEST, "verification/tests"}:
        raise ValueError("unexpected or missing source, cache or output")
    manifest = root/MANIFEST
    if manifest.is_symlink() or inventory(root, FILES) != manifest.read_bytes():
        raise ValueError("distribution digest mismatch")


def reproduce(dest):
    if sys.implementation.name != "cpython" or sys.version_info[:3] != (3,10,12):
        raise ValueError("requires CPython 3.10.12")
    if dest.is_symlink():
        raise ValueError("output must not be a link")
    dest = dest.resolve()
    if dest == ROOT or ROOT in dest.parents:
        raise ValueError("choose a new directory outside the package")
    if not dest.exists() and any((p/".git").exists() for p in dest.parents):
        raise ValueError("choose an output outside the repository")
    verify(ROOT)
    dest.mkdir(mode=0o700)
    for name in INPUTS + [MANIFEST]:
        path = dest/name
        path.parent.mkdir(exist_ok=True, parents=True)
        with path.open("xb") as out:
            out.write((ROOT/name).read_bytes())
    # Only the copied inputs and a digest list exist in the child at startup.
    run = [sys.executable, "-B", "-s", "-S"]
    opts = dict(cwd=dest, env=environment(), check=True)
    subprocess.run(run+["verification/reproduce.py", "--calculate"], **opts)
    verify(dest)
    subprocess.run(run+["verification/check_paper.py"], **opts)
    subprocess.run(run+["verification/tests/test_suite.py"], **opts)
    verify(dest)
    print("[Calculated] PASS. Regenerated all outputs and verified SHA256SUMS.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--calculate"]:
        from check_paper import regenerated, compare
        for name, data in regenerated().items():
            if name == "paper/main.tex":
                compare(ROOT/name, data)
            else:
                with (ROOT/name).open("xb") as out:
                    out.write(data)
    elif len(sys.argv) == 3 and sys.argv[1] == "--from-scratch":
        reproduce(Path(sys.argv[2]))
    else:
        raise SystemExit("usage: reproduce.py --from-scratch NEW_DIRECTORY")
