"""Create a fresh standalone calculation from this folder. No downloaded inputs."""
import os,sys,subprocess,hashlib,shutil,json
from pathlib import Path
if not __debug__ or os.getenv('PYTHONOPTIMIZE'):
    raise SystemExit('Unoptimized Python required')
if len(sys.argv)!=3 or sys.argv[1]!='--from-scratch':
    raise SystemExit('Use python3 reproduce.py --from-scratch NEW_DIRECTORY')
source=Path(__file__).resolve().parent
dst=Path(sys.argv[2]).expanduser()
if dst.is_symlink() or dst.exists(): raise SystemExit('Fresh destination required')
dst=dst.resolve()
if source in dst.parents or source==dst:raise SystemExit('Use a directory outside this package')
files=['model.py','check_paper.py','main.tex','tests/test_calculation.py','requirements.txt']
manifest={}
for row in (source/'SHA256SUMS').read_text().splitlines():
    key,path=row.split('  ',1)
    if path in manifest or '..' in Path(path).parts or Path(path).is_absolute():raise SystemExit('Invalid manifest')
    manifest[path]=key
disk={p.relative_to(source).as_posix() for p in source.rglob('*') if p.is_file() and p!=source/'SHA256SUMS' and p.name!='.DS_Store'}
if disk!=set(manifest) or not set(files)<=disk:raise SystemExit('Unexpected or missing input files. Start from a clean copy.')
for f in disk:
    obj=source/f
    if obj.is_symlink() or hashlib.sha256(obj.read_bytes()).hexdigest()!=manifest[f]:raise SystemExit('Changed file '+f)
dst.mkdir(mode=0o700)
(dst/'tests').mkdir()
for f in files:shutil.copyfile(source/f,dst/f)
env={'PYTHONDONTWRITEBYTECODE':'1','PYTHONHASHSEED':'0','LC_ALL':'C','PYTHONUTF8':'1'}
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):env[key]='1'
def run(*args):
    subprocess.run([sys.executable,'-B','-S',*args],env=env,cwd=dst,check=True)
run('check_paper.py','--write')
run('-m','unittest','discover','-v','-s','tests')
with (dst/'RESULT.json').open('x') as receipt:
    json.dump(dict(provenance='[Calculated]',python=sys.version.split()[0],inputs={f:manifest[f] for f in files},
      outputs={f:hashlib.sha256((dst/f).read_bytes()).hexdigest() for f in ['tables.json','audit.json']}),receipt,indent=2)
print('[Calculated] Regenerated all short tables, both charts and the five-contact example.')

