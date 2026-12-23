"""Compare the calculated table and the exact reviewed statements with main.tex."""
import csv
import hashlib
import math
from pathlib import Path
import re
import sys
from model import CALC, rows

ROOT = Path(__file__).resolve().parent
REVIEWED = "a258e1ecf8f063e2432b403711e244cc47b10220e59d90f616033d866fb77a5a"
TABLE = re.compile(r'\\midrule\n(?P<body>.*?)\\bottomrule', re.S)


def check(tex, results):
    text = Path(tex).read_text(encoding='utf8')
    data = list(rows())
    with Path(results).open(newline='', encoding='utf8') as fh:
        actual = list(csv.reader(fh))
    expected = [['provenance', 'theta_deg', 'ratio_1', 'ratio_3_over_2']]
    expected.extend([CALC, *row] for row in data)
    if actual != expected:
        raise ValueError('The result CSV differs from regeneration with model.rows()')
    with Path(results).with_name('trajectory.csv').open(newline='', encoding='utf8') as fh:
        graph = list(csv.reader(fh))
    if len(graph) != 102 or graph[0] != ['provenance', 't_over_T', 'position_over_peak']:
        raise ValueError('Missing trajectory samples')
    for i, (tag, x, y) in enumerate(graph[1:]):
        ref = math.sin(math.pi*i/100)**2
        if tag != CALC or x != f'{i/100:.2f}' or not abs(float(y)-ref) < 5.1e-13:
            raise ValueError('Trajectory disagrees with the half-angle identity')
    matches = list(TABLE.finditer(text))
    if len(matches) != 1:
        raise ValueError('Missing, duplicate or malformed angle table')
    a, b = matches[0].span('body')
    lines = ['$'+r'{}^\circ$ & {} & {}\\'.format(*row) for row in data]
    if text[a:b] != '\n'.join(lines)+'\n':
        raise ValueError('Wrong entry, sign, row, precision or ordering in the table')
    # Sentinels for normalization, delay sign, limits and units.
    for phrase in (
            r'domain=0:1,samples=101] plot (\x,{(1-cos(360*\x))/2})',
            r'\frac{\pi}{4}\int_{\RR^3\setminus\{0\}}',
            r'\dd\nu=\frac{\dd^3p}{4\pi^2K},\quad K=|p|>0.',
            r'd=\frac{4\pi}{L^3}', r'\frac{\Delta^3}{4\pi^2 K_m}',
            r'$V=3c/5$', r'$|V|<c$', r'\ge1-|\beta|>0',
            r'\frac{\kappa\omega(1-\mu^2)}{4\pi^2\hbar c^3 T}',
            r'\frac{\kappa Q^2 V^2}{8\pi\hbar c^3}',
            r'\ee^{\ii s[x-\beta\mu(1-\cos x)]}',
            r'{12c^3(1-\beta^2)^{3/2}}', r'$4|s\beta\mu|^{27}/27!$',
            r'=\frac{q^2\beta^2}{4}', r'$0.09$ photons', r'$0.18$ in the same units',
            r'$8\pi f^2/c^3$', r'$\omega/\Omega=1$ & $\omega/\Omega=3/2$'):
        if phrase not in text:
            raise ValueError('Changed or missing formula: '+phrase)
    # Catch sign, inequality or prose drift anywhere outside the regenerated rows.
    digest = hashlib.sha256((text[:a]+text[b:]).encode()).hexdigest()
    if digest != REVIEWED:
        raise ValueError('The manuscript outside the calculated rows changed')
    print(CALC, 'All table values, labels and rounded digits match. Text matches the reviewed version.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use ordinary Python without optimization')
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 check_paper.py PATH_TO_ANGLES_CSV')
    check(ROOT/'main.tex', sys.argv[1])
