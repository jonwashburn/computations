"""Build the numerical results in a fresh external directory."""
import argparse
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
SOURCES = ('README.md', 'model.py', 'check_paper.py', 'main.tex', 'tests/test_checks.py',
           'consistency.py', 'diagnostics.py', 'requirements.txt')
CALC = '[Calculated]'


def clean_environment():
    env = {'LC_ALL': 'C', 'TZ': 'UTC', 'PYTHONHASHSEED': '0',
           'PYTHONNOUSERSITE': '1', 'OMP_NUM_THREADS': '1', 'BLIS_NUM_THREADS': '1',
           'OPENBLAS_NUM_THREADS': '1', 'VECLIB_MAXIMUM_THREADS': '1',
           'MKL_NUM_THREADS': '1', 'NUMEXPR_NUM_THREADS': '1'}
    if 'SYSTEMROOT' in os.environ:
        env['SYSTEMROOT'] = os.environ['SYSTEMROOT']
    return env


def validate():
    seen = set()
    manifest = ROOT/'SHA256SUMS'
    if manifest.is_symlink():
        raise ValueError('Unexpected manifest link')
    for line in manifest.read_text('utf8').splitlines():
        h, name = line.split('  ', 1)
        file = ROOT/name
        if (name in seen or Path(name).is_absolute() or '..' in Path(name).parts
                or file.is_symlink() or ROOT not in file.resolve().parents
                or not file.is_file() or hashlib.sha256(file.read_bytes()).hexdigest() != h):
            raise ValueError('Invalid or changed file: '+name)
        seen.add(name)
    if not set((*SOURCES, 'reproduce.py')).issubset(seen):
        raise ValueError('Incomplete manifest')
    found = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
             and p != manifest and '__pycache__' not in p.parts}
    if found != seen:
        raise ValueError('Missing or extra files in the distribution')


def build(target):
    out = target.expanduser().resolve()
    if target.expanduser().is_symlink() or ROOT in out.parents or ROOT == out or (ROOT.parent.name == 'papers'
            and ROOT.parent.parent in out.parents):
        raise ValueError('Choose a fresh directory outside the repository')
    validate()
    out.mkdir(parents=True, exist_ok=False)
    for name in SOURCES:
        (out/name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT/name, out/name)
    def run(*args):
        subprocess.run([sys.executable, '-B', '-S', *args], cwd=out,
                       check=True, env=clean_environment())
    run('-c', 'import model; model.generate(".")')
    run('consistency.py')
    run('diagnostics.py')
    run('check_paper.py')
    run('-m', 'unittest', 'discover', '-s', 'tests')
    print(CALC, 'Reproduced the numerical results and passed the mutation tests in', out)


if __name__ == '__main__':
    if not __debug__ or sys.flags.optimize or os.environ.get('PYTHONOPTIMIZE'):
        raise SystemExit('Remove PYTHONOPTIMIZE and run without -O')
    if sys.implementation.name != 'cpython' or sys.version_info[:2] < (3, 10):
        raise SystemExit('Use CPython 3.10 or newer. Reference runtime is 3.10.12.')
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--from-scratch', type=Path, required=True, metavar='NEW-DIRECTORY')
    build(args.parse_args().from_scratch)
