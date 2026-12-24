"""Verify distribution, copy only inputs, execute in a new isolated directory."""
import sys
if not __debug__ or __import__('os').environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Optimized Python is unsupported")
import argparse,os,hashlib,shutil,subprocess
from pathlib import Path
BASE=Path(__file__).resolve().parent
MINIMAL=("main.tex","model.py","check_paper.py","independent.py","calculate.py","tests/test_paper.py")

def verify_files():
    manifest={}
    for row in (BASE/"SHA256SUMS").read_text().splitlines():
        h,rel=row.split("  ",1)
        if rel in manifest:raise ValueError("duplicate file")
        manifest[rel]=h
    paths=[p for p in BASE.rglob("*")]
    if any(p.is_symlink() for p in paths):raise ValueError("source symlink")
    actual={p.relative_to(BASE).as_posix():hashlib.sha256(p.read_bytes()).hexdigest()
            for p in paths if p.is_file() and p!=BASE/"SHA256SUMS"}
    if actual!=manifest:raise ValueError("missing, extra, cached, or changed source")
    if any(p.name=="__pycache__" or p.suffix in (".pyc",".pyo") for p in paths):raise ValueError("cached source")
    return actual

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--from-scratch",type=Path,required=True)
    args=parser.parse_args()
    if sys.version_info[:3]!=(3,10,12):raise SystemExit("Use CPython 3.10.12")
    hashes=verify_files()
    out=args.from_scratch.resolve()
    if BASE==out or BASE in out.parents or out.exists() or args.from_scratch.is_symlink():
        raise SystemExit("Choose a new directory outside this package")
    out.mkdir(mode=0o700,parents=True,exist_ok=False)
    for rel in MINIMAL:
        (out/rel).parent.mkdir(exist_ok=True)
        b=(BASE/rel).read_bytes()
        if hashlib.sha256(b).hexdigest()!=hashes[rel]:raise ValueError("source changed")
        with (out/rel).open("xb") as f:f.write(b)
    env=dict(PATH=os.defpath,LC_ALL="C.UTF-8",TZ="UTC",PYTHONHASHSEED="0",PYTHONNOUSERSITE="1",
             OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")
    subprocess.run([sys.executable,"-B","-S","calculate.py"],env=env,cwd=out,check=True)
    print("[Calculated] Fresh output in",out)
if __name__=="__main__":main()

