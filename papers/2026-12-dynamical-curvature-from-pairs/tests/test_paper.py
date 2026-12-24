"""Altered manuscripts, altered models and altered distributions must all be refused."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "model")]
import calculate  # noqa: E402
import check_paper as checker  # noqa: E402
import engine as e  # noqa: E402
import reproduce as runner  # noqa: E402

MUTATIONS = [
    (r"p\mapsto p+\sigma\,|z|^2\,q", r"p\mapsto p-\sigma\,|z|^2\,q"),
    ("in 4, 16 and 4 of the 24", "in 4, 14 and 6 of the 24"), ("total price $1/2$", "total price $1/32$"),
    (r"2h\,\Delta V-|\Delta q|^2+h^2", r"2h\,\Delta V-|\Delta q|^2-h^2"), (r"ds^2=2\,du\,dv+q", r"ds^2=2\,du\,dv-q"),
    (r"V=\tfrac12\,q\cdot p", r"V=q\cdot p"), (r"\sin2\omega u&-\cos2\omega u", r"\sin2\omega u&\cos2\omega u"),
    (r"\tfrac32\,\Lambda T", r"\tfrac12\,\Lambda T"), (r"exactly when $s^2<\omega^2$", r"exactly when $s^2>\omega^2$"),
    (r"\lambda^2=-\omega^2\pm s^2", r"\lambda^2=\omega^2\pm s^2"), ("0.06120", "0.06210"), (r"farther than $\omega/\beta=5/3$", r"farther than $\omega/\beta=4/3$"), ("$41/16$ and $9/16$", "$41/16$ and $7/16$"),
    (r"mE=\ell^2+J^2", r"mE=\ell^2-J^2"), (r"\diag(3,1,1,1)", r"\diag(1,1,1,1)"), (r"-\frac{3J^2}{m^2}\,\diag", r"-\frac{J^2}{m^2}\,\diag"),
    (r"\rho=\frac{3}{4\tau^2}", r"\rho=\frac{4}{3\tau^2}"), (r"4\ell^2-2J^2", r"4\ell^2-J^2"), ("$-48/25$ & $-16/25$\\\\\n0", "$-48/25$ & 16/25\\\\\n0"),
    (r"exactly while $2\ell^2<J^2$", r"exactly while $\ell^2<J^2$"), (r"\ip PP\ip YZ\bigr).", r"\ip YZ\bigr)."),
    (r"D_n+hV_n+\tfrac12h^2E_n", r"D_n+hV_n+h^2E_n"), (r"2A^{-1/2}\,du", r"2A^{1/2}\,du"), (r"-\frac{A_uA_v}{2A^{3/2}}", r"\frac{A_uA_v}{2A^{3/2}}"),
    ("0.953288", "0.953289"), (r"$A_0=8/3$", r"$A_0=7/3$"), (r"$1/16$, $1/16$ and $-1/8$", r"$1/8$, $1/8$ and $-1/4$"), (r"$(2,2,-4)/(9", r"$(2,2,-2)/(9"),
    ("1.4/.8/b/berry", "1.4/0/a/deep"), (r"\caption{\Calc\ Two pairs", r"\caption{Two pairs"), (r"\Bnd\ The last", "The last"),
    (r"K(u)=s^2\begin", r"K(u)=\begin"), (r"\Lambda T\,e^{(1+B)T}", r"\Lambda T\,e^{(1-B)T}"), (r"=s^2(\cos2\omega u\;", r"=(\cos2\omega u\;"),
    (r"The stress of each stream is $\tfrac{E}{2m}", r"The stress of each stream is $\tfrac{E}{m}"), (r"k_\flat=dt\mp dx^i", r"k_\flat=m(dt\mp dx^i)"),
    (r"$L=A^{-1/2}$", r"$L=A^{1/2}$"), (r"\xi=(\tfrac\omega\beta\sin\beta u,\cos\beta u)", r"\xi=(\cos\beta u,\tfrac\omega\beta\sin\beta u)"),
    (r"\tfrac14\Lambda T^2h+\tfrac16", r"\tfrac18\Lambda T^2h+\tfrac16"), (r"+t^2(W_XW_Y", r"+t(W_XW_Y"), (r"ds^2=d\tau^2-\frac{d\zeta^2}{2", r"ds^2=d\tau^2-\frac{d\zeta^2}{"),
    (r"{-3/((1+\x*\x)", r"{-1/((1+\x*\x)"), (r"\fill (2.5,2.5)", r"\fill (2.5,1.5)"), (r"\Lambda=5.42", r"\Lambda=3.42"),
    (r"\caption{\Assu\ Choices", r"\caption{\Calc\ Choices"), (r"\caption{\Calc\ Largest", r"\caption{\Assu\ Largest"),
    (r"-\mathcal D_\psi(v)", r"+\mathcal D_\psi(v)"), (r"\begin{pmatrix}1&z\\0&1\end{pmatrix},", r"\begin{pmatrix}1&0\\z&1\end{pmatrix},"),
    (r"Each axis carries the power $E$", r"The six streams carry the power $E$"), (r"-\tfrac14T^2h+\tfrac1{12}Th^2", r"-\tfrac14T^2h+\tfrac16Th^2"),
    (r"{\textnormal{[Assumed]}}", r"{\textnormal{[Calculated]}}"), (r"{$-\tfrac14$},5/", r"{$+\tfrac14$},5/"), (r"(-1,0)--(2.1,0)", r"(-1,1)--(2.1,1)"),
    (r"$2L\,du\,dv-A\,(dx^2+dy^2)$ with $L$ and $A$ functions", r"$2L\,du\,dv$ with $L$ and $A$ functions"),
    ("and we do not derive the general field equations", "and we derive the general field equations"),
]


class Manuscript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex = (ROOT / "main.tex").read_text(encoding="utf-8")
        cls.data = json.loads(calculate.calculate()[1]["fixtures.json"])

    def test_original_passes(self):
        self.assertEqual(checker.check(self.tex, self.data), 33)

    def test_altered_statements_are_refused(self):
        tried = 0
        for before, after in MUTATIONS:
            with self.subTest(change=before):
                self.assertIn(before, self.tex)
                with self.assertRaises(ValueError):
                    checker.check(self.tex.replace(before, after, 1), self.data)
                tried += 1
        self.assertEqual(tried, len(MUTATIONS))

    def test_a_change_in_any_numbered_equation_is_refused(self):
        for label, text, _ in checker.FORMULAS:
            head = "\\label{eq:" + label + "}"
            at = self.tex.index(head) + len(head)
            end = self.tex.index("\\end{equation}", at)
            middle = (at + end) // 2
            for altered in (self.tex[:at] + "2" + self.tex[at:], self.tex[:end] + "+1" + self.tex[end:], self.tex[:middle] + "x" + self.tex[middle:]):
                with self.subTest(equation=label), self.assertRaises(ValueError):
                    checker.check(altered, self.data)

    def test_joined_control_words_and_unlisted_equations_are_refused(self):
        extra = "\\section{Reproducing"
        for before, after in ((r"V=\tfrac12\,q\cdot p", r"V=\tfrac12\,q\cdotp"), (extra, "\\begin{equation}1=2\\end{equation}\n" + extra), (extra, "\\begin{align}1&=2\\end{align}\n" + extra)):
            with self.subTest(change=after):
                self.assertIn(before, self.tex)
                with self.assertRaises(ValueError):
                    checker.check(self.tex.replace(before, after, 1), self.data)

    def test_redefined_macros_are_refused(self):
        for before, after in ((r"\newcommand{\Ric}{\operatorname{Ric}}", r"\newcommand{\Ric}{-\operatorname{Ric}}"),
                              (r"\newcommand{\adj}{^{\dagger}}", r"\newcommand{\adj}{}"),
                              (r"\raggedbottom", r"\raggedbottom\renewcommand{\tr}{\det}"),
                              (r"\raggedbottom", r"\raggedbottom\def\Lambda{2}")):
            with self.subTest(change=after):
                self.assertIn(before, self.tex)
                with self.assertRaises(ValueError):
                    checker.check(self.tex.replace(before, after, 1), self.data)

    def test_reordered_equations_are_refused(self):
        with self.assertRaises(ValueError):
            checker.check(self.tex.replace("{eq:area}", "{eq:hold}").replace("{eq:rad}", "{eq:area}"), self.data)

    def test_altered_fixtures_are_refused(self):
        for path, value in ((("wave", "convergence", 2, "error"), 0.02), (("expansion", "table", 7, "residual"), "3"),
                            (("crossing", "refinement", 1, "area"), 0.8), (("orders", "counts", "0"), 15)):
            data = json.loads(json.dumps(self.data))
            node = data
            for k in path[:-1]:
                node = node[k]
            self.assertNotEqual(node[path[-1]], value)
            node[path[-1]] = value
            with self.subTest(path=path), self.assertRaises(ValueError):
                checker.check(self.tex, data)


class AlteredModel(unittest.TestCase):
    def refuse(self, name, wrong, part):
        with self.subTest(changed=name), mock.patch.object(e, name, wrong):
            with self.assertRaises(ValueError):
                part(calculate.Record())

    def test_wrong_models_are_refused(self):
        sign, null, streams, reading, rec = e.slope_sign, e.null_ricci, e.six_streams, e.reading, e.area_recurrence
        wave, exact, loop = e.rotating_wave, e.wave_exact_float, e.square_loop
        self.refuse("slope_sign", lambda w: -sign(w), calculate.orders)
        self.refuse("reading", lambda q, p: 2 * reading(q, p), calculate.wave)
        self.refuse("rotating_wave", lambda S, w, c, s, at: wave(S, w, -s, c, at), calculate.wave)
        self.refuse("wave_exact_float", lambda S, w, u, q, p: exact(S, w, u, (q[1], q[0]), p), calculate.wave)
        self.refuse("SCHEDULES", {"forward": "baBA", "backward": "abAB", "adjacent": "aAbB"}, calculate.wave)
        self.refuse("square_loop", lambda X, Y, t: loop(Y, X, t), calculate.loops)
        self.refuse("null_ricci", lambda s: null(s) + 1, calculate.expansion)
        self.refuse("six_streams", lambda m, E, C0=1: streams(m, 2 * E, C0), calculate.expansion)
        self.refuse("generator", lambda P, X: e.scale(2, e.add(e.mul(e.hermitian(P), e.adj(e.hermitian(X))), e.mul(e.hermitian(X), e.adj(e.hermitian(P))), -1)), calculate.loops)
        self.refuse("area_recurrence", lambda h, E: [(2 * D, V) for D, V in rec(h, E)], calculate.crossing)


class Distribution(unittest.TestCase):
    def build(self, folder):
        for name in runner.SOURCES + runner.RESULTS:
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes((ROOT / name).read_bytes())
        self.sign(folder)

    @staticmethod
    def sign(folder):
        names = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file() and p.name != "SHA256SUMS")
        (folder / "SHA256SUMS").write_text("".join(hashlib.sha256((folder / n).read_bytes()).hexdigest() + "  " + n + "\n" for n in names), encoding="ascii")

    def test_changes_to_files_are_refused(self):
        with TemporaryDirectory() as t:
            root = Path(t).resolve()
            self.build(root)
            self.assertIn("main.tex", runner.read_inputs(root))
            target = root / "model/engine.py"
            original = target.read_bytes()
            target.write_bytes(original + b"\n")
            with self.assertRaises(ValueError):
                runner.read_inputs(root)
            target.write_bytes(original)
            (root / "extra.txt").write_text("x", encoding="ascii")
            with self.assertRaises(ValueError):
                runner.read_inputs(root)
            (root / "extra.txt").unlink()
            (root / "main.tex").unlink()
            (root / "main.tex").symlink_to(root / "check_paper.py")
            with self.assertRaises(ValueError):
                runner.read_inputs(root)

    def test_added_folders_belong_in_the_list(self):
        with TemporaryDirectory() as t:
            root = Path(t).resolve()
            self.build(root)
            (root / "referee").mkdir()
            (root / "referee/round1.md").write_text("report", encoding="ascii")
            with self.assertRaises(ValueError):
                runner.read_inputs(root)
            self.sign(root)
            self.assertIn("referee/round1.md", runner.read_inputs(root))

    def test_existing_or_internal_destination_is_refused(self):
        with TemporaryDirectory() as t:
            root = Path(t).resolve()
            with self.assertRaises(OSError):
                runner.new_target(root)
            with self.assertRaises(ValueError):
                runner.new_target(ROOT / "inside")
        self.assertFalse((ROOT / "inside").exists())

    def test_optimized_python_is_refused(self):
        for script in ("reproduce.py", "model/engine.py"):
            done = subprocess.run([sys.executable, "-O", "-B", str(ROOT / script)], capture_output=True, text=True)
            self.assertNotEqual(done.returncode, 0)
            self.assertIn("without -O", done.stderr)


if __name__ == "__main__":
    unittest.main()
