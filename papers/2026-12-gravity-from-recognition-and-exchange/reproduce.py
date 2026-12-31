"""Rebuild numerical examples in a fresh directory outside the repository."""
import argparse, hashlib, os, subprocess, sys
from pathlib import Path
if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Optimized runs are unsupported")
base=Path(__file__).resolve().parent
cli=argparse.ArgumentParser()
cli.add_argument("--from-scratch",required=True,type=Path)
out=cli.parse_args().from_scratch.resolve()
repo=next((p for p in (base,*base.parents) if (p/".git").exists()),base)
if out.is_relative_to(repo) or out.exists():
    raise SystemExit("Supply a new directory outside the repository")
files={"check_paper.py","scale.py","matter.py","main.tex","source.sha256",
       "requirements.txt","reproduce.py","tests/test_errors.py"}
verified={}
for entry in (base/"SHA256SUMS").read_text().splitlines():
    digest,name=entry.split("  ",1)
    p=(base/name).resolve()
    assert p.is_relative_to(base) and name not in verified
    b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest,name
    verified[name]=b
assert files<=verified.keys()
out.mkdir(parents=True,exist_ok=False)
(out/"tests").mkdir()
for name in sorted(files):
    (out/name).write_bytes(verified[name])
env=dict(PATH=os.defpath,LC_ALL="C",PYTHONHASHSEED="0",PYTHONUTF8="1",
         OMP_NUM_THREADS="1",OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",
         NUMEXPR_NUM_THREADS="1",VECLIB_MAXIMUM_THREADS="1")
for args in (["check_paper.py"],["-m","unittest","discover","-s","tests"]):
    subprocess.run([sys.executable,"-B","-s",*args],cwd=out,env=env,check=True)
