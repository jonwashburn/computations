#!/usr/bin/env python3
"""Damage the model or the paper on purpose and require the alarm to go off."""
import argparse
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# (what is damaged, file, original, replacement, group that must object)
MODEL = [
    ("left store charged for the drop at B", "engine", "left - 3 * a + b * Fr(3, 4)", "left - 3 * a - b * Fr(3, 4)", "opening"),
    ("right store refunded for the rise at C", "engine", "right - 3 * c + d * Fr(3, 4)", "right + 3 * c + d * Fr(3, 4)", "opening"),
    ("orders exchanged", "engine", 'X, Y = "prq", "qrp"', 'X, Y = "qrp", "prq"', "opening"),
    ("middle swap removed", "engine", "return (a, c, b, d), left, right", "return (a, b, c, d), left, right", "histories"),
    ("equality at the threshold excluded", "engine", "else (l2 < 0 or r2 < 0)", "else (l2 <= 0 or r2 <= 0)", "opening"),
    ("digit counts the wrong order", "engine", "return Y * j + X * (4 - j) + DOWN", "return X * j + Y * (4 - j) + DOWN", "histories"),
    ("one loop too few", "engine", "X * (4 - j) + DOWN", "X * (3 - j) + DOWN", "histories"),
    ("base word changed", "engine", "return X * 3 + Y * 2", "return X * 2 + Y * 3", "histories"),
    ("scale not lowered", "engine", 'DOWN, UP = "prp", "qrq"', 'DOWN, UP = "r", "r"', "histories"),
    ("digits read backward", "engine", "return tuple(reversed(out))", "return tuple(out)", "histories"),
    ("cost offset wrong", "engine", "6 + Fr(9, M) * (m + Fr(1, 4))", "6 + Fr(9, M) * (m + Fr(1, 2))", "histories"),
    ("comparison threshold shifted", "engine", "21 + Fr(9, M) * (m - k - Fr(1, 2))", "21 + Fr(9, M) * (m - k)", "histories"),
    ("echo without the outer swap", "engine", 'return (H(m, n) + "s") * 2', "return H(m, n) * 2", "histories"),
    ("shared family keeps one port", "engine", "alternating(ds[1:], OTHER[port])", "alternating(ds[1:], port)", "stray"),
    ("routed family climbs at D", "engine", 'port = "A" if place < a else "D"', 'port = "D"', "stray"),
    ("response narrowed", "engine", "return K * smooth_step(2.0 * d)", "return K * smooth_step(2.5 * d)", "visible"),
    ("no step control in the pulse", "engine", "while rate(f + h * k1) < 0.8 * k1:", "while False:", "solver"),
    ("limits from neighboring pairs only", "engine", "for m, k in pairs or ((m, k) for m in range(M) for k in range(M)):", "for m, k in pairs or ((m, k) for k in range(M) for m in (k, k + 1) if m < M):", "stray"),
    ("loss acts as a gain", "engine", "return K - law(u * expm1(f) - v)", "return K + law(u * expm1(f) - v)", "opening"),
    ("last withdrawals of the wrong size", "counts", "            total = total + lost(D - u * (1 - Fr(1, 4 ** j)), kappa)\n            if", "            total = total + lost(D - u * (1 - Fr(1, 2 ** j)), kappa)\n            if", "visible"),
    ("output floor ignored in the long run", "counts", "low, high = lost(D - u, kappa), ", "low, high = lost(D, kappa), ", "visible"),
    ("reserve left out of the plan", "counts", "target = V - u - Fr(3, 4) - t", "target = V - u - Fr(3, 4)", "visible"),
    ("one repetition too few", "counts", "J = least_integer(need / lost(d - 3 * t, kappa))", "J = least_integer(need / lost(d - 3 * t, kappa)) - 1", "visible"),
    ("tail of the ceiling left out", "counts", "return I(total.lo, (total + remainder(D, kappa, terms())).hi)", "return I(0)", "visible"),
    ("phase turns the wrong way", "engine", "return z * cos(t) + y * sin(t), y * cos(t) - z * sin(t)", "return z * cos(t) - y * sin(t), y * cos(t) + z * sin(t)", "phase"),
    ("conjugate stretched with the position", "engine", "return rotate(z * g, y / g, theta)", "return rotate(z * g, y * g, theta)", "phase"),
    ("meter amplitude wrong", "engine", "15.0 / 8.0 * cos(2.0 * theta)", "13.0 / 8.0 * cos(2.0 * theta)", "metering"),
    ("supply error counted once", "engine", "(1.0 - 2.0 * rho) * q", "(1.0 - rho) * q", "metering"),
    ("phase error counted once", "engine", "- 2.0 * b)\n", "- b)\n", "metering"),
    ("binary settings do not shrink", "engine", "t = pi / (2.0 * d * 2 ** j)", "t = pi / (2.0 * d)", "metering"),
    ("strict count rounds down", "engine", "return -(-q.numerator // q.denominator)", "return q.numerator // q.denominator", "counts"),
    ("contrast curve sign", "engine", "return log((a + exp(t * exp(-a * t))) / (a + exp(-a * t)))", "return log((a + exp(t * exp(a * t))) / (a + exp(-a * t)))", "optimum"),
    ("savings ignored in the finite walk", "engine", "saved += 1.0 - exp(-x)", "saved += 0.0", "optimum"),
    ("turning condition altered", "curve", "- 1 - a * (-u).exp()", "- 2 - a * (-u).exp()", "optimum"),
]

PAPER = [
    ("comparison made strict", r"completes exactly when $m\le k$", "completes exactly when $m<k$"),
    ("comparison reversed", r"completes precisely for $m\le k$", r"completes precisely for $m\ge k$"),
    ("margin doubled", r"\abs{R-21}<\frac{9}{2M}", r"\abs{R-21}<\frac{9}{M}"),
    ("opening supply", r"It has $4\frac14$", r"It has $4\frac34$"),
    ("stores exchanged", "stores contain $(23/4,17/4)$", "stores contain $(17/4,23/4)$"),
    ("interval endpoints", r"$15/4\le R<6$", r"$15/4<R<6$"),
    ("strict endpoints", r"$15/4<R\le 6$", r"$15/4\le R<6$"),
    ("price", "gives $9/8$. The two", "gives $9/4$. The two"),
    ("threshold on detector error", r"e<\frac{15}{8}\sin w", r"e\le\frac{15}{8}\sin w"),
    ("sine and cosine", r"e<\tfrac{15}{8}\cos(\pi\rho+2b)", r"e<\tfrac{15}{8}\sin(\pi\rho+2b)"),
    ("slope sign", r"$(0,-3/4)$ & $3/4$", r"$(0,3/4)$ & $3/4$"),
    ("slopes swapped", "$(-15/4,0)$ and $(0,-15/4)$", "$(0,-15/4)$ and $(-15/4,0)$"),
    ("gain mismatch bound", "below $27/(168M-36)$", "below $27/(168M+36)$"),
    ("gain mismatch at n = 2", r"\simeq0.0014$", r"\simeq0.014$"),
    ("gain shortfall", r"$\varepsilon\simeq3.2\%$", r"$\varepsilon\simeq6.4\%$"),
    ("supplies with light at A", "are $(17/4,17/4)$ after $X$", "are $(17/4,13/2)$ after $X$"),
    ("counts row", "1 & $3/16$  & 27  & 23  & 11", "1 & $3/16$  & 27  & 21  & 11"),
    ("counts rows exchanged", "0 & $3/4$   & 7   & 6   & 3\\\\\n1 & $3/16$  & 27  & 23  & 11\\\\", "1 & $3/16$  & 27  & 23  & 11\\\\\n0 & $3/4$   & 7   & 6   & 3\\\\"),
    ("optimum digit", "0.722949 & 0.485319", "0.722949 & 0.485391"),
    ("optimum rows exchanged", "1.25 & 3.033879 & 2.427103 & 0.603614 & 0.546832", "1.25 & 3.329801 & 2.219867 & 0.519790 & 0.594646"),
    ("critical value", "1.053751695", "1.053751965"),
    ("critical intensity", "0.702501130", "0.702510130"),
    ("plotted point", "(2.7,0.4853227)", "(2.7,0.4852327)"),
    ("existence reversed", "a test exists exactly when $u<D$", "a test exists exactly when $u>D$"),
    ("count law", r"\frac{\exp(M/2)}{2\mathrm e}", r"\frac{\exp(M/4)}{2\mathrm e}"),
    ("stray light power", r"\frac{T}{512 M^2}", r"\frac{T}{512 M}"),
    ("stray light sides exchanged", r"\eta_*\ \le\ \frac{201600 T}{M^2}", r"\eta_*\ \ge\ \frac{201600 T}{M^2}"),
    ("stray value", r"$\nu\simeq1.64\times10^{-11}$", r"$\nu\simeq1.46\times10^{-11}$"),
    ("history word", r"H_{js}=Y^j X^{4-j}", r"H_{js}=X^j Y^{4-j}"),
    ("curve exponent", r"\exp(t e^{-at})", r"\exp(t e^{at})"),
    ("contrast sides exchanged", r"F_T(\alpha)+\varepsilon\le H", r"H+\varepsilon\le F_T(\alpha)+0"),
    ("darkness sides exchanged", r"\sigma\le H-\varepsilon", r"\sigma\ge H-\varepsilon"),
    ("routing row", "$15x+(12-9j/4)y$", "$15x+(18-9j/4)y$"),
]

# Exit 1 with the first failing calculation, or exit 3 with the exception.
RUN = """
import sys
sys.path.insert(0, '.')
from model import checks
try:
    rows = dict(checks.GROUPS)[sys.argv[1]]()[0]
except Exception as err:
    print('stopped by ' + type(err).__name__)
    sys.exit(3)
bad = [r for r in rows if not r[3]]
if bad:
    print('failed at ' + bad[0][1])
sys.exit(1 if bad else 0)
"""


def model_case(case):
    what, name, old, new, group = case
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(ROOT / "model", Path(tmp) / "model", ignore=shutil.ignore_patterns("__pycache__"))
        f = Path(tmp) / "model" / (name + ".py")
        text = f.read_text()
        if text.count(old) != 1:
            return what, "passage found %d times" % text.count(old), ""
        f.write_text(text.replace(old, new))
        p = subprocess.run([sys.executable, "-B", "-c", RUN, group], cwd=tmp, capture_output=True, text=True)
        how = p.stdout.strip()
        return what, None if p.returncode in (1, 3) and how else "not detected", how


def paper_case(case):
    what, old, new = case
    text = (ROOT / "paper/main.tex").read_text()
    if text.count(old) != 1:
        return what, "passage found %d times" % text.count(old), ""
    with tempfile.TemporaryDirectory() as tmp:
        f = Path(tmp) / "main.tex"
        f.write_text(text.replace(old, new))
        p = subprocess.run([sys.executable, "-B", str(ROOT / "check_paper.py"), "--paper", str(f)], capture_output=True, text=True)
        return what, None if p.returncode and "MISMATCH" in p.stdout else "not detected", "mismatch in the paper text"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    # The untouched package must pass first, or a detection would mean nothing.
    clean = subprocess.run([sys.executable, "-B", str(ROOT / "check_paper.py")], capture_output=True).returncode == 0
    groups = sorted({c[4] for c in MODEL})
    with ThreadPoolExecutor(args.workers) as pool:
        ok = pool.map(lambda g: subprocess.run([sys.executable, "-B", "-c", RUN, g], cwd=ROOT).returncode == 0, groups)
        clean &= all(ok)
        done = list(pool.map(model_case, MODEL)) + list(pool.map(paper_case, PAPER))
    bad = [z for z in done if z[1]]
    for what, err, how in done:
        print("%s  %s  (%s)" % ("MISSED  " if err else "DETECTED", what, err or how))
    if not clean:
        print("the untouched package does not pass")
    kinds = [sum(not err and how.startswith(z) for _, err, how in done) for z in ("failed", "stopped", "mismatch")]
    print("%d by a failed calculation, %d because the program stopped with an exception, %d by the text comparison" % tuple(kinds))
    print("%d of %d planted errors detected" % (len(done) - len(bad), len(done)))
    raise SystemExit(1 if bad or not clean else 0)


if __name__ == "__main__":
    main()
