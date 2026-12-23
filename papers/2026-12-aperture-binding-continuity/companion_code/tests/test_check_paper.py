"""Adversarial tests for check_paper.py: mutates signs, rounding, fractions, bounds, decoy rows, tags, formulas, and fixtures.

    python3 tests/test_check_paper.py

Tests tests/stub_paper.tex + tests/stub_map.json thoroughly, checks README.md filenames, CLI options,
and 11 selected numerical strings, and automatically mutates printed values, table cells, and formulas
in the real manuscript whenever paper/main.tex (or ../paper/main.tex) is complete and readable.
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import re
import sys
import tempfile
import unittest
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import check_paper as cp  # noqa: E402


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return json.load(f)


FILE = next(p for p in ("out/fixtures.json", "published/fixtures.json") if os.path.isfile(os.path.join(ROOT, p)))
NUMBERS = load(FILE)
STUB = cp.read_source(os.path.join(HERE, "stub_paper.tex"))
PLAN = load("tests/stub_map.json")


def readable_manuscript():
    path = cp.find_manuscript(ROOT)
    if not path:
        return None
    try:
        tex = cp.read_source(path)
        if not list(cp.values_in(tex, cp.body_start(tex))):
            return None
        return path
    except (OSError, ValueError):
        return None


MANUSCRIPT = readable_manuscript()


def defects(tex, numbers=NUMBERS, plan=PLAN):
    return cp.check(tex, numbers, plan)[0]


class StubAdversarial(unittest.TestCase):
    def change(self, old, new, count=1, say=None):
        self.assertIn(old, STUB)
        found = defects(STUB.replace(old, new, count))
        self.assertTrue(found, f"not noticed: {old} -> {new}")
        if say:
            self.assertTrue(any(say in d for d in found), found)

    def test_undamaged_stub_passes(self):
        self.assertEqual(defects(STUB), [])

    # --- signs
    def test_sign_mutations(self):
        self.change(r"{0.6996}", r"{-0.6996}", say="wrong sign")
        self.change(r"{0.699\ldots}", r"{-0.699\ldots}", say="wrong sign")
        self.change(r"{\frac{683}{4100}}", r"{-\frac{683}{4100}}", say="computed 683/4100")
        self.change(r"{2\sqrt{2}}", r"{-2\sqrt{2}}", say="computed")
        self.change(r"{\sqrt{6}}", r"{-\sqrt{6}}", say="computed")
        self.change(r"{\frac{1}{12}}", r"{-\frac{1}{12}}", say="computed 1/12")
        # Unbraced multi-token TeX arguments, doubled signs, and stray unary minus (with or without TeX spacing) outside \val
        self.change(r"{\frac{1}{12}}", r"{\frac{1}12}", say="computed 1/12")
        self.change(r"{<10^{-13}}", r"{<10^-13}", say="as an inequality")
        self.change(r"{0.8034}", r"{+-0.8034}", say="cannot read")
        self.change(r"{683/4100}", r"{+-683/4100}", say="cannot read")
        self.change(r"$\val{aperture.history.after_10.signature}{2.5804}$", r"$-\val{aperture.history.after_10.signature}{2.5804}$", say="stray unary minus")
        self.change(r"$\val{aperture.history.after_10.signature}{2.5804}$", r"$-\,\val{aperture.history.after_10.signature}{2.5804}$", say="stray unary minus")
        self.change(r"is $\val{aperture.history.after_10.signature}{2.5804}$", r"is -\val{aperture.history.after_10.signature}{2.5804}", say="stray unary minus")
        # Genuine binary subtraction inside math mode remains permitted
        self.assertEqual(defects(STUB.replace("nothing here is a computed result", r"complement $1 - \val{aperture.history.after_10.outside}{0.1966}$")), [])

    # --- rounding & precision
    def test_last_digit_drift(self):
        for old, new in (
            ("{0.6996}", "{0.6995}"),
            ("{0.6996}", "{0.6997}"),
            ("{0.8034}", "{0.8035}"),
            ("{0.8034}", "{0.8033}"),
            ("{2.5804}", "{2.5805}"),
            ("{0.1666}", "{0.1665}"),
            ("{0.8650}", "{0.8651}"),
            ("{0.2443}", "{0.2442}"),
            ("{0.6221}", "{0.6222}"),
            ("{0.3004}", "{0.3005}"),
            (r"{0.699\ldots}", r"{0.700\ldots}"),
        ):
            self.change(old, new)

    def test_fraction_and_integer_mutations(self):
        for old, new in (
            (r"{\frac{683}{4100}}", r"{\frac{683}{4101}}"),
            (r"{\frac{683}{4100}}", r"{\frac{682}{4100}}"),
            ("{2049/16400}", "{2049/16401}"),
            ("{257/1548}", "{257/1547}"),
            ("{3/16}", "{5/16}"),
            ("{3/16}", "{3/0}"),
            ("{98{,}400}", "{98{,}401}"),
            ("{98{,}400}", "{9{,}840}"),
            ("later_act.cases}{99}", "later_act.cases}{98}"),
        ):
            self.change(old, new)

    def test_too_few_digits_and_printed_as_zero(self):
        self.change("{0.8034}", "{0.8}", say="one digit")
        self.change("{0.2443}", "{0.0}", say="zero")
        self.change("{2.5804}", "{3}", say="one digit")

    def test_closed_forms_mutated(self):
        for old, new in (
            (r"{\frac{1}{\sqrt{2}}}", r"{\frac{1}{\sqrt{3}}}"),
            (r"{\sqrt{6}}", r"{\sqrt{5}}"),
            (r"{2\sqrt{2}}", r"{2\sqrt{3}}"),
            (r"{\frac{5-\sqrt{5}}{8}}", r"{\frac{5+\sqrt{5}}{8}}"),
            (r"{\frac{5-\sqrt{5}}{8}}", r"{\frac{5-\sqrt{5}}{7}}"),
        ):
            self.change(old, new, say="computed")

    # --- inequalities and bounds
    def test_flipped_or_tampered_bounds(self):
        self.change("{<10^{-13}}", "{>10^{-13}}", say="wrong way")
        self.change("{<10^{-13}}", r"{\ge 10^{-13}}", say="wrong way")
        self.change("{<10^{-13}}", "{<10^{-15}}", say="tested limit")
        self.change("{<10^{-13}}", "{<10^{-6}}", say="tested limit")
        self.change("agrees.bound}{<10^{-13}}", "agrees.bound}{10^{-13}}", say="must be printed as an inequality")
        self.change("agrees.bound}{<10^{-13}}", "agrees.bound}{-(1/10000000000000)}", say="must be printed as an inequality")
        self.change("agrees.bound}{<10^{-13}}", "agrees.bound}{<-10^{-13}}", say="tested limit")
        self.change("agrees.worst_miss}{<10^{-13}}", r"agrees.worst_miss}{2.7\times10^{-51}}", say="rounding of the machine")
        self.change("agrees.worst_miss}{<10^{-13}}", "agrees.worst_miss}{-(1/10000000000000)}", say="rounding of the machine")

    def test_tampered_preamble_macros_and_exact_snippets(self):
        self.change(r"\newcommand{\val}[2]{#2}", r"\newcommand{\val}[2]{-#2}", say="macro definition tampered")
        self.change(r"\newcommand{\val}[2]{#2}", r"\def\val#1#2{-#2}", say="forbidden redefinition")
        self.change(r"\newcommand{\val}[2]{#2}", r"\expandafter\def\csname val\endcsname#1#2{-#2}", say="unsupported TeX primitive")
        self.change(r"\newcommand{\val}[2]{#2}", "", say="macro declaration missing")
        self.change(r"\begin{document}", "\\begin{document}\n\\renewcommand{\\val}[2]{-#2}", say="forbidden redefinition")
        self.change(r"\newcommand{\Calc}{[Calculated]}", r"\newcommand{\Calc}{[Assumed]}", say="macro definition tampered")
        self.change(r"\newcommand{\Calc}{[Calculated]}", r"\newcommand{\Calc}{{\small[Assumed]}\phantom{[Calculated]}}", say="macro definition tampered")
        self.change(r"\newcommand{\Calc}{[Calculated]}", r"\def\Calc{[Assumed]}", say="forbidden redefinition")
        self.change("is one perspective if and only if", "is one perspective only if", say="required snippet")

    def test_ordinary_inequality_bounds(self):
        self.assertEqual(defects(STUB.replace("after_10.share}{0.8034}", "after_10.share}{>0.8}")), [])
        self.change("after_10.share}{0.8034}", "after_10.share}{>0.85}", say="does not hold")
        self.change("after_10.share}{0.8034}", "after_10.share}{<0.8}", say="does not hold")
        self.change("after_10.share}{0.8034}", "after_10.share}{<20}", say="factor of ten")

    # --- decoy row swaps and table attacks
    def test_swap_unified_reference_with_lockstep(self):
        r1 = r"unified reference & \val{binding.k2049.reference}{683/4100} & \val{binding.k2049.reference}{0.1666} \\"
        r2 = r"lockstep & \val{binding.k2049.lockstep}{0} & \val{binding.k2049.lockstep}{0.0000} \\"
        self.assertIn(r1, STUB)
        self.assertIn(r2, STUB)
        swapped = STUB.replace(r1, "@@@").replace(r2, r1).replace("@@@", r2)
        found = defects(swapped)
        self.assertTrue(any("tab:matched" in d and "row 2" in d for d in found), found)
        self.assertTrue(any("tab:matched" in d and "row 4" in d for d in found), found)

    def test_swap_continuity_witness_and_dead_wire(self):
        w = r"witness & \val{continuity.table.witness.accounts_beyond}{3} & \val{continuity.table.witness.phi}{3/16} & \val{continuity.table.witness.takes_part}{yes} & \Input, \Calc \\"
        d = r"dead wire & \val{continuity.table.dead_wire.accounts_beyond}{3} & \val{continuity.table.dead_wire.phi}{3/16} & \val{continuity.table.dead_wire.takes_part}{no} & \Input, \Calc \\"
        swapped = STUB.replace(w, "@@@").replace(d, w).replace("@@@", d)
        found = defects(swapped)
        self.assertTrue(any("tab:continuity" in x and "row 2" in x for x in found), found)
        self.assertTrue(any("tab:continuity" in x and "row 3" in x for x in found), found)

    def test_flip_takes_part_yes_to_no(self):
        self.change("witness.takes_part}{yes}", "witness.takes_part}{no}", say="computed yes")
        self.change("dead_wire.takes_part}{no}", "dead_wire.takes_part}{yes}", say="computed no")

    def test_swap_printed_values_between_decoy_and_reference(self):
        bad = STUB.replace("binding.k2049.reference}{683/4100}", "binding.k2049.reference}{0}").replace("binding.k2049.lockstep}{0}", "binding.k2049.lockstep}{683/4100}")
        found = defects(bad)
        self.assertGreaterEqual(len([d for d in found if "binding.k2049." in d]), 2, found)

    def test_swap_table_headings_and_drop_row(self):
        self.change(r"History & Exact $\phi$ & Decimal \\", r"History & Decimal & Exact $\phi$ \\", say="tab:matched, row 1")
        self.change(r"lockstep & \val{binding.k2049.lockstep}{0} & \val{binding.k2049.lockstep}{0.0000} \\", "", say="6 rows, 7 in the list")

    # --- provenance tags
    def test_missing_or_forged_provenance_tags(self):
        self.change(r"Lengths \Input, $\phi$ columns \Calc.", r"Lengths \Input.", say="holds [Calculated] numbers and does not say so")
        self.change(r"Lengths \Input, $\phi$ columns \Calc.", r"Lengths \Calc, $\phi$ columns \Input.", say="table caption altered")
        self.change(r"witness.takes_part}{yes} & \Input, \Calc", r"witness.takes_part}{yes} & \Calc", say="holds a [Model input / derived bound] number")
        self.change(r"dead_wire.takes_part}{no} & \Input, \Calc", r"dead_wire.takes_part}{no} & \Assumed", say="is marked [Assumed]")

    # --- formula and postulate mutations
    def test_formula_sign_flips(self):
        for old, new, label in (
            (r"\share A + \share O = 1", r"\share A - \share O = 1", "eq:double"),
            (r"0 \le \share A \le 1", r"0 \ge \share A \le 1", "eq:double"),
            (r"\cos^2 t\,\share{A}(0) + \sin^2 t", r"\cos^2 t\,\share{A}(0) - \sin^2 t", "eq:dial"),
            (r"L = \frac{1 + V}{2}", r"L = \frac{1 - V}{2}", "after eq:dial"),
            (r"\share A = 1 - \frac{1}{2}H((1+V)/2)", r"\share A = 1 + \frac{1}{2}H((1+V)/2)", "thm:even"),
            (r"is $2\sqrt{1+V^2}$", r"is $2\sqrt{1-V^2}$", "thm:even"),
            (r"$\phi(B) > \theta$", r"$\phi(B) < \theta$", "post:binding"),
        ):
            self.change(old, new, say=f"{label}: another formula")
        # Matrix row separator \\ vs column separator & must not collapse in bare_formula
        m_2x2 = r"\begin{pmatrix} c & -s \\ s & c \end{pmatrix}"
        m_1x4 = r"\begin{pmatrix} c & -s & s & c \end{pmatrix}"
        self.assertNotEqual(cp.bare_formula(m_2x2), cp.bare_formula(m_1x4))

    # --- keys, bare numbers, includes, and fixture tampering
    def test_unknown_key_and_untagged_numbers(self):
        self.change("binding.k2049.reference}{0.1666}", "binding.k2049.nonexistent}{0.1666}", say="no number with this key")
        self.change("binding.k2049.reference}{0.1666}", "binding.k2049}{0.1666}", say="group")
        self.change(r"\val{aperture.history.after_10.share}{0.8034}", "0.8034", say="has no key")
        for bare in ("0.501", "$.98765$", r"$10^{-9}$", "12{,}345", "1024", r"$\frac{17}{32}$", "683/4100"):
            found = defects(STUB.replace("nothing here is a computed result", f"nothing here is {bare}"))
            self.assertTrue(any("has no key" in d for d in found), bare)
        # Dirac basis kets like \ket{000} and \ket{111} are basis labels, not bare numbers
        self.assertEqual(defects(STUB.replace("nothing here is a computed result", r"state $(\ket{000}+\ket{111})/\sqrt{2}$")), [])

    def test_included_files_and_error_locations(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "sections"))
            with open(os.path.join(d, "sections", "part.tex"), "w", encoding="utf-8") as f:
                f.write(r"Mutated share: $\val{aperture.history.after_10.share}{0.9999}$.")
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(STUB.replace(r"\begin{thebibliography}", "\\input{sections/part}\n\\begin{thebibliography}"))
            found = defects(cp.read_source(os.path.join(d, "main.tex")))
            self.assertTrue(any("sections/part.tex:1" in x and "aperture.history.after_10.share" in x for x in found), found)

            for bad_src, err in ((r"\input{missing_section}", FileNotFoundError), (r"\input{main}", ValueError)):
                with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                    f.write(bad_src)
                with self.assertRaises(err):
                    cp.read_source(os.path.join(d, "main.tex"))

    def test_mutated_fixtures_underneath_stub(self):
        for path, patch in (
            ("aperture.history.after_10.share", {"value": 0.8040}),
            ("aperture.history.after_10.share", {"tag": "[Assumed]"}),
            ("binding.theta", {"tag": "[Calculated]"}),
            ("whole.rule", {"tag": "[Calculated]"}),
            ("aperture.double_entry.agrees.worst_miss", {"value": 2e-13}),
            ("binding.k2049.reference", {"value": 0.17, "exact": "683/4000"}),
            ("binding.k2049.lockstep", {"value": 0.1, "exact": "1/10"}),
            ("continuity.table.witness.takes_part", {"text": "no"}),
        ):
            mut = copy.deepcopy(NUMBERS)
            cp.look_up(mut, path).update(patch)
            self.assertTrue(defects(STUB, mut), f"fixture mutation not noticed: {path}")

    def test_works_without_map(self):
        # Without a map, \val errors, bare numbers, and missing table tags are still caught
        self.assertEqual(cp.check(STUB.replace("The page number 144 of a textbook is listed as allowed.", ""), NUMBERS, plan=None)[0], [])
        self.assertTrue(cp.check(STUB.replace("{0.8034}", "{0.8035}"), NUMBERS, plan=None)[0])
        self.assertTrue(cp.check(STUB.replace(r"Lengths \Input, $\phi$ columns \Calc.", r"Lengths \Input."), NUMBERS, plan=None)[0])


class CommandLine(unittest.TestCase):
    def run_cli(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "main.tex")
            with open(p, "w", encoding="utf-8") as f:
                f.write(text)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = cp.main(["--paper", p, "--map", os.path.join(HERE, "stub_map.json"), "--numbers", os.path.join(ROOT, FILE)])
            return code, buf.getvalue()

    def test_exit_codes(self):
        self.assertEqual(self.run_cli(STUB)[0], 0)
        self.assertEqual(self.run_cli(STUB.replace("{0.8034}", "{0.8035}"))[0], 1)
        self.assertEqual(self.run_cli("")[0], 1)


@unittest.skipUnless(MANUSCRIPT, "complete manuscript not present")
class LiveManuscript(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tex = cp.read_source(MANUSCRIPT)
        map_file = os.path.join(ROOT, "paper_map.json")
        cls.plan = load("paper_map.json") if os.path.isfile(map_file) else None

    def test_live_manuscript_passes_cleanly(self):
        self.assertEqual(cp.check(self.tex, NUMBERS, self.plan)[0], [])

    def test_every_printed_val_is_sensitive_to_mutation(self):
        tex, start = self.tex, cp.body_start(self.tex)
        missed = []
        for key, shown, _, _ in cp.values_in(tex, start):
            digit = re.search(r"\d(?=\D*$)", shown)
            wrong = []
            if digit:
                wrong.append(shown[:digit.start()] + str((int(digit[0]) + 5) % 10) + shown[digit.end():])
            leaf = cp.look_up(NUMBERS, key)
            v = leaf.get("value") if isinstance(leaf, dict) else leaf
            if v not in (0, None) and "<" not in shown and not re.search(r"\\(ln|log|pi|sqrt)", shown):
                wrong.append(shown.replace("-", "", 1) if re.match(r"[\s${]*-", shown) else "-" + shown.strip("$"))
            for r1, r2 in (("<", ">"), (r"\le", r"\ge"), (r"\ge", r"\le")):
                if r1 in shown:
                    wrong.append(shown.replace(r1, r2))
            missed += [(key, w) for w in wrong if cp.compare(key, w, NUMBERS) is None]
        self.assertEqual(missed, [])

    def test_every_table_cell(self):
        if not self.plan:
            self.skipTest("no paper_map.json")
        plan, missed, tried = self.plan["tables"], [], 0
        for name, t in cp.tables_in(self.tex).items():
            if name not in plan:
                continue
            text, rows = cp.flat_matrices(t["text"]), [r["raw"].strip() for r in t["rows"]]
            self.assertEqual(self._table_defects(text, name), [])
            damaged = []
            for a, b in zip(rows, rows[1:]):
                if text.count(a) == text.count(b) == 1:
                    damaged.append((a, text.replace(a, "@@@").replace(b, a).replace("@@@", b)))
            for row in rows:
                cells = cp.cells_of(row)
                for j, c in enumerate(cells):
                    if cp.cell_text(c):
                        damaged.append((c.strip(), text.replace(row, "&".join(cells[:j] + [" "] + cells[j + 1:]), 1)))
                    if j and cp.cell_text(c) != cp.cell_text(cells[j - 1]):
                        damaged.append((c.strip(), text.replace(row, "&".join(cells[:j - 1] + [c, cells[j - 1]] + cells[j + 1:]), 1)))
            self.assertTrue(all(new != text for _, new in damaged), name)
            tried += len(damaged)
            missed += [(name, what) for what, new in damaged if not self._table_defects(new, name)]
        self.assertEqual(missed, [])
        self.assertGreater(tried, 150)

    def test_every_formula(self):
        if not self.plan:
            self.skipTest("no paper_map.json")
        tex, start, missed, tried = self.tex, cp.body_start(self.tex), [], 0
        self.assertEqual(cp.check_formulas(tex, self.plan)[0], [])
        no_formula = re.compile(r"\\label\s*\{[^}]*\}|\\\\\s*\[[^\]]*\]|\\(?:c?ref|eqref|cite\w*)\s*\{[^}]*\}|\\(?:begin|end)\s*\{[^}]*\}(?:\[[^\]]*\])?")
        for places, read in ((cp.DISPLAY, cp.formulas_in), (cp.STATEMENT, cp.statements_in)):
            for m in places.finditer(tex, start):
                text = m[0]
                skip = {i for x in no_formula.finditer(text) for i in range(*x.span())} | {i for *_, a, b in cp.values_in(text) for i in range(a, b)}
                inside = range(len(text)) if places is cp.DISPLAY else [i for x in re.finditer(r"(?<!\\)\$.+?(?<!\\)\$", cp.DISPLAY.sub(lambda d: " " * len(d[0]), text), re.S) for i in range(*x.span())]
                want, first = [f["text"] for f in read(text).values()], True
                for i in inside:
                    other = {"+": "-", "-": "+", "=": "<", "<": ">", ">": "<"}.get(text[i]) or (str((int(text[i]) + 1) % 10) if text[i].isdigit() else None)
                    if i in skip or not other:
                        continue
                    tried += 1
                    wrong = text[:i] + other + text[i + 1:]
                    noticed = [f["text"] for f in read(wrong).values()] != want
                    if first:
                        noticed, first = noticed and len(cp.check_formulas(tex[:m.start()] + wrong + tex[m.end():], self.plan)[0]) > 0, False
                    if not noticed:
                        missed.append(text[max(0, i - 20):i + 20])
        self.assertEqual(missed, [])
        self.assertGreater(tried, 300)

    def _table_defects(self, text, name):
        alone = name.startswith("after ")
        short = name.split(",")[0]
        whole = "\\label{" + short[6:] + "}" + text if alone else "\\begin{table}" + text + "\\end{table}"
        return cp.check_tables(whole, NUMBERS, {short: self.plan["tables"][name]}, strict=True)[0]


class ReadmeVerification(unittest.TestCase):
    """Checks that key numbers, files, and CLI options quoted in README.md match the live package."""

    def test_readme_files_and_options_exist(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        for name in re.findall(r"`((?:tests/)?\w+\.(?:py|json|txt))`", readme):
            if name in ("fixtures.json", "TESTS.txt", "PAPER_KEYS.txt", "REPORT.txt", "paper_map.json"):
                continue
            self.assertTrue(os.path.isfile(os.path.join(ROOT, name)), f"README names missing file: {name}")
        with open(os.path.join(ROOT, "reproduce.py"), encoding="utf-8") as f:
            repro = f.read()
        for opt in ("--from-scratch", "--paper", "--without-paper"):
            self.assertIn(f'"{opt}"', repro)

    def test_readme_key_numbers_match_fixtures(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            readme = f.read()
        checks = [
            ("683/4100", NUMBERS["binding"]["k2049"]["reference"]["exact"]),
            ("0.1666", f"{NUMBERS['binding']['k2049']['reference']['value']:.4f}"),
            ("0.6996", f"{NUMBERS['aperture']['history']['after_8']['share']['value']:.4f}"),
            ("0.8034", f"{NUMBERS['aperture']['history']['after_10']['share']['value']:.4f}"),
            ("2.5804", f"{NUMBERS['aperture']['history']['after_10']['signature']['value']:.4f}"),
            ("0.2443", f"{NUMBERS['aperture']['silence']['contrast']['earlier_act_signal']['value']:.4f}"),
            ("202", str(NUMBERS["meta"]["tests"]["passed"]["value"])),
            ("1/12", NUMBERS["binding"]["theta"]["exact"]),
            ("3/16", NUMBERS["continuity"]["table"]["witness"]["phi"]["exact"]),
            ("2/11", NUMBERS["continuity"]["table"]["parked_outside"]["phi"]["exact"]),
            ("12/97", NUMBERS["continuity"]["table"]["parked_inside"]["phi"]["exact"]),
        ]
        for printed, expected in checks:
            self.assertEqual(printed, expected)
            self.assertIn(printed, readme)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} paper-checker tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
