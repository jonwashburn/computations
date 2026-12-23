"""One command, a new directory, and no cached results."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

if not __debug__ or os.environ.get('PYTHONOPTIMIZE'):
    raise SystemExit("Optimized Python is unsupported")
root=Path(__file__).resolve().parent
inputs=("main.tex","optics.py","check_paper.py","requirements.txt","tests/test_optics.py","reproduce.py")
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--from-scratch",type=Path,required=True,metavar="NEW_DIRECTORY")
    out=parser.parse_args().from_scratch.resolve()
    if out.exists() or out.is_relative_to(root) or any((p/".git").exists() for p in out.parents):
        parser.error("Use a new directory outside the repository")
    listed={}
    for line in (root/"SHA256SUMS").read_text().splitlines():
        digest,name=line.split("  ",1)
        path=root/name
        if not path.resolve().is_relative_to(root) or path.is_symlink() or name in listed:
            raise ValueError("Bad manifest path")
        if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            raise ValueError("Modified input "+name)
        listed[name]=digest
    if not set(inputs)<=listed.keys():
        raise ValueError("Incomplete manifest")
    out.mkdir(parents=True,exist_ok=False)
    for name in inputs:
        (out/name).parent.mkdir(exist_ok=True)
        shutil.copyfile(root/name,out/name)
        if hashlib.sha256((out/name).read_bytes()).hexdigest()!=listed[name]:
            raise ValueError("Copy mismatch "+name)
    env={**os.environ, "PYTHONHASHSEED":"0","PYTHONDONTWRITEBYTECODE":"1"}
    for key in ["OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS","VECLIB_MAXIMUM_THREADS"]:
        env[key]="1"
    env.pop("PYTHONPATH",None)
    script="""from pathlib import Path
import sympy,mpmath
assert (sympy.__version__,mpmath.__version__)==("1.12","1.2.1")
from optics import results, save
from check_paper import check
data=results()
check(Path("main.tex").read_text(),data)
save(Path.cwd(),data)
print("[Calculated] Recomputed symbolic identities, detector example, table and figure data.")
print("The manuscript digest and display texts match fixed references.")
print("The text comparison does not derive equations from LaTeX or test physical premises.")
print("[Assumed]", *data["[Assumed]"], sep=" | ")
"""
    subprocess.run([sys.executable,"-B","-c",script],cwd=out,env=env,check=True)
    subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests","-v"],cwd=out,env=env,check=True)

if __name__=="__main__":
    main()
