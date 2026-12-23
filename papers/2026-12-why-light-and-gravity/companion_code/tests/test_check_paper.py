"""Adversarial mutation tests for check_paper.py and README.md.

    python3 tests/test_check_paper.py

Deliberately flips signs, swaps table rows/columns/cells, flips inequality directions,
corrupts rounding, removes provenance tags, injects bare unkeyed numbers, alters
displayed formulas and theorems, and mutates fixtures underneath the manuscript.
Every single defect MUST be caught.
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
MANUSCRIPT = cp.find_manuscript(ROOT)
REAL_PLAN = load("paper_map.json")


def defects(tex, numbers=NUMBERS, plan=PLAN):
    return cp.check(tex, numbers, plan)[0]


class StubManuscriptMutations(unittest.TestCase):
    def change(self, old, new, count=1, say=None):
        self.assertIn(old, STUB)
        found = defects(STUB.replace(old, new, count))
        self.assertTrue(found, f"not noticed: {old} -> {new}")
        if say:
            self.assertTrue(any(say in d for d in found), found)

    def test_undamaged_stub_passes(self):
        self.assertEqual(defects(STUB), [])

    # --- signs
    def test_sign_flips(self):
        self.change(r"mirror.count_2.sign}{-1}", r"mirror.count_2.sign}{1}", say="computed -1")
        self.change(r"shift_clause.sample.light.z_9}{-\frac{1}{10}}", r"shift_clause.sample.light.z_9}{\frac{1}{10}}", say="computed -1/10")
        self.change(r"shift_clause.sample.light.z_9}{-0.10}", r"shift_clause.sample.light.z_9}{0.10}", say="wrong sign")
        self.change(r"atom.charges.down}{-\frac{1}{3}}", r"atom.charges.down}{\frac{1}{3}}", say="computed -1/3")
        self.change(r"titanium_and_platinum.difference}{-1.5\times10^{-15}}", r"titanium_and_platinum.difference}{1.5\times10^{-15}}", say="wrong sign")
        self.change(r"pull_ratio.electron_and_proton}{2.2687\times10^{39}}", r"pull_ratio.electron_and_proton}{2.2687\times10^{-39}}")
        self.change(r"direction_number}{\frac{3+4i}{10}}", r"direction_number}{\frac{3-4i}{10}}", say="computed")
        self.change(r"direction_number}{0.3+0.4i}", r"direction_number}{0.3-0.4i}", say="computed")
        self.change(r"order.difference}{\frac{1}{2}i}", r"order.difference}{-\frac{1}{2}i}", say="computed")

    def test_doubled_signs_and_tampered_macros_and_captions(self):
        # Doubled signs must be rejected, not silently stripped
        self.change(r"atom.charges.down}{-\frac{1}{3}}", r"atom.charges.down}{--\frac{1}{3}}", say="cannot read")
        self.change(r"mirror.count_2.sign}{-1}", r"mirror.count_2.sign}{--1}", say="cannot read")
        self.change(r"mirror.count_4.sign}{1}", r"mirror.count_4.sign}{++1}", say="cannot read")
        self.change(r"shift_clause.sample.light.z_9}{-0.10}", r"shift_clause.sample.light.z_9}{+-0.10}", say="cannot read")
        # Tampered, deleted, aliased, or reversed rendering, helper, and provenance macros must be caught
        self.change(r"\newcommand{\val}[2]{#2}", r"\newcommand{\val}[2]{-#2}", say="pass #2 unchanged")
        self.change(r"\newcommand{\val}[2]{#2}", "", say="missing")
        self.change(r"\newcommand{\half}{\tfrac{1}{2}}", r"\newcommand{\half}{\tfrac{1}{3}}", say="expand to 1/2")
        self.change(r"\newcommand{\ii}{\mathrm{i}}", r"\newcommand{\ii}{-\mathrm{i}}", say="expand to i")
        self.change(r"\newcommand{\ii}{\mathrm{i}}", "", say="missing its preamble definition")
        self.change(r"\newcommand{\ang}[2]{\langle #1, #2 \rangle}", r"\newcommand{\ang}[2]{\langle #2, #1 \rangle}", say="preserve (#1, #2) order")
        self.change(r"\newcommand{\sq}[2]{[ #1, #2 ]}", r"\newcommand{\sq}[2]{[ #2, #1 ]}", say="preserve (#1, #2) order")
        self.change(r"\begin{document}", "\\let\\half\\pi\n\\begin{document}", say="low-level redefinition/aliasing")
        self.change(r"\newcommand{\Calc}{[Calculated]}", r"\newcommand{\Calc}{[Assumed]}", say="must expand exactly to [Calculated]")
        self.change(r"\newcommand{\Calc}{[Calculated]}", r"\newcommand{\Calc}{[Calculated] [Assumed]}", say="must expand exactly to [Calculated]")
        self.change(r"\begin{document}", "\\begin{document}\n\\renewcommand{\\val}[2]{-#2}", say="must not be redefined")
        # Unbraced negative exponents in scientific notation must be rejected
        self.change(r"atom_neutrality.limit}{<10^{-21}}", r"atom_neutrality.limit}{<10^-21}", say="cannot read")
        # Broken citations, swapped defined citations, swapped figure files, and broken cross-references must be caught
        self.change(r"\cite{a}", r"\cite{MissingSource}", say="undefined citation")
        self.change(r"\cite{a}", r"\cite{b}", say="citations in 'sec:one' changed")
        self.change(r"\includegraphics{stub_fig.pdf}", r"\includegraphics{other_fig.pdf}", say="figure file changed")
        self.change(r"\ref{sec:one}", r"\ref{sec:missing}", say="undefined reference")
        # Swapped provenance tags or words in table or figure captions must be caught
        self.change(r"\caption{Selected counts on the ladder. \Calc}", r"\caption{Selected counts on the ladder. \Input \Calc}", say="caption changed")
        self.change(r"\caption{Stub ladder summary showing count-2 and count-4 strengths. \Calc}", r"\caption{Wrong ladder summary. \Calc}", say="figure caption changed")
        # Exact small-denominator rationals must not accept rounded decimals or loose inequalities
        self.change(r"atom.charges.down}{-\frac{1}{3}}", r"atom.charges.down}{-0.33}", say="must match exactly")
        self.change(r"atom.charges.up}{\frac{2}{3}}", r"atom.charges.up}{<1}", say="exact equality")
        # Per-column table provenance tag overrides must resolve accurately
        self.assertEqual(cp.tag_of(NUMBERS, "deflection.curve.rows.0.0"), "[Model input / derived bound]")
        self.assertEqual(cp.tag_of(NUMBERS, "deflection.curve.rows.0.1"), "[Calculated]")
        self.assertEqual(cp.tag_of(NUMBERS, "marks.sky.rows.0.0"), "[Model input / derived bound]")
        self.assertEqual(cp.tag_of(NUMBERS, "marks.sky.rows.0.3"), "[Calculated]")

    # --- rounding, digits, fractions, closed forms
    def test_last_digit_and_rounding(self):
        for old, new in (
            ("{0.61237}", "{0.61238}"),
            ("{0.61237}", "{0.61236}"),
            (r"{0.612\ldots}", r"{0.613\ldots}"),
            ("{938.783}", "{938.784}"),
            ("{11.314}", "{11.313}"),
            (r"{2.2687\times10^{39}}", r"{2.2688\times10^{39}}"),
            ("{0.3+0.4i}", "{0.3+0.5i}"),
        ):
            self.change(old, new)

    def test_fractions_and_integers(self):
        for old, new in (
            ("angles.30.count_6}{1/2}", "angles.30.count_6}{1/3}"),
            ("gravity.z_9}{121/10}", "gravity.z_9}{120/10}"),
            ("tried}{19{,}682}", "tried}{19{,}683}"),
            ("pass}{20}", "pass}{21}"),
            ("direction_number.re}{3/10}", "direction_number.re}{4/10}"),
            ("direction_number.im}{2/5}", "direction_number.im}{3/5}"),
        ):
            self.change(old, new)

    def test_closed_forms_and_text_formulas(self):
        # Also verify \ii and \half macros used in manuscript preamble
        self.assertIsNone(cp.compare("deflection.angles.30.count_6", r"\half", NUMBERS))
        self.assertIsNone(cp.compare("self_action.order.difference", r"\half\ii", NUMBERS))
        self.assertIsNone(cp.compare("kinematics.deflected.direction_number", r"\frac{3+4\ii}{10}", NUMBERS))
        self.assertIsNotNone(cp.compare("self_action.order.difference", r"-\half\ii", NUMBERS))
        for old, new in (
            (r"{\frac{\sqrt{6}}{4}}", r"{\frac{\sqrt{5}}{4}}"),
            (r"{\frac{\sqrt{6}}{4}}", r"{-\frac{\sqrt{6}}{4}}"),
            (r"{8\sqrt{2}}", r"{8\sqrt{3}}"),
            (r"{\sin(\theta)}", r"{-\sin(\theta)}"),
            (r"{\sqrt{3/2}\sin(\theta)}", r"{\sqrt{5/2}\sin(\theta)}"),
        ):
            self.change(old, new)

    # --- inequalities
    def test_flipped_or_shifted_inequalities(self):
        self.change("{<10^{-21}}", "{>10^{-21}}", say="wrong way")
        self.change("{<10^{-21}}", r"{\ge 10^{-21}}", say="wrong way")
        self.change("{<10^{-21}}", "{<10^{-22}}", say="tested limit")
        self.change("{<10^{-21}}", "{<10^{-18}}", say="tested limit")
        self.change(r"{\le 2.6\times10^{-6}}", r"{\ge 2.6\times10^{-6}}", say="wrong way")
        self.change(r"{\le 2.6\times10^{-6}}", r"{\le 2.9\times10^{-6}}", say="tested limit")
        # Ordinary inequalities
        self.assertEqual(defects(STUB.replace("{0.61237}", "{<0.7}")), [])
        self.change("{0.61237}", "{<0.6}", say="does not hold")
        self.change("{0.61237}", "{>0.7}", say="does not hold")
        self.change("{0.61237}", "{<50}", say="factor of ten")

    # --- table swaps and provenance tags
    ROW_LIGHT = r"light & \val{counts.2.powers_read}{0} & $\val{counts.2.mirror_sign}{-1}$ & \val{counts.2.free_strengths}{3} \\"
    ROW_GRAV = r"gravity & \val{counts.4.powers_read}{1} & $\val{counts.4.mirror_sign}{1}$ & \val{counts.4.free_strengths}{1} \\[2pt]"

    def test_swapped_rows_labels_headings_cells_columns(self):
        # Swap two full rows
        found = defects(STUB.replace(self.ROW_LIGHT, "@@@").replace(self.ROW_GRAV, self.ROW_LIGHT).replace("@@@", self.ROW_GRAV))
        self.assertTrue(any("row 2" in d for d in found) and any("row 3" in d for d in found), found)
        # Swap labels only
        found = defects(STUB.replace("light & \\val", "@@@ & \\val").replace("gravity & \\val", "light & \\val").replace("@@@ & \\val", "gravity & \\val"))
        self.assertTrue(any("row 2, column 1" in d for d in found), found)
        # Swap headings
        self.change("Count & Powers read & Mirror sign & Free strengths", "Count & Mirror sign & Powers read & Free strengths", say="row 1, column 2")
        # Swap two cells inside a row
        self.change(r"\val{counts.2.powers_read}{0} & $\val{counts.2.mirror_sign}{-1}$", r"$\val{counts.2.mirror_sign}{-1}$ & \val{counts.2.powers_read}{0}", say="column 2")
        # Missing row, duplicate row, missing column
        self.change(self.ROW_LIGHT, "", say="3 rows, 4 in the list")
        self.change(self.ROW_LIGHT, self.ROW_LIGHT + "\n" + self.ROW_LIGHT, say="5 rows, 4 in the list")
        self.change(r" & \val{counts.2.free_strengths}{3}", "", say="3 columns, 4 in the list")
        # Uncaptioned formula table
        self.change(r"$g \to -g$", r"$g \to +g$", say="after tab:words, row 1, column 2")

    def test_provenance_tags(self):
        self.change(r"\caption{Selected counts on the ladder. \Calc}", r"\caption{Selected counts on the ladder.}", say="does not say so")
        self.change(r"neutrality limit & $\val{measured.atom_neutrality.limit}{<10^{-21}}$ & \Input", r"neutrality limit & $\val{measured.atom_neutrality.limit}{<10^{-21}}$ & \Calc", say="[Model input / derived bound] number and is marked")
        self.change(r"up quark charge & $\val{atom.charges.up}{\frac{2}{3}}$ & \Calc", r"up quark charge & $\val{atom.charges.up}{\frac{2}{3}}$ & \Assumed", say="[Calculated] number and is marked")

    # --- formulas & theorems
    def test_formula_and_theorem_mutations(self):
        for old, new, label in (
            ("n/2 - 1", "n/2 + 1", "eq:soft"),
            ("= 0 .", "= 1 .", "eq:soft"),
            ("1 + (-1)^{n/2} = 0", "1 - (-1)^{n/2} = 0", "eq:pair"),
            ("(-1)^{2/2} = -1", "(-1)^{2/2} = +1", "after eq:pair"),
            ("$c_n = (-1)^{n/2}$", "$c_n = (-1)^{n}$", "thm:mirror"),
            ("$1 + c_n$", "$1 - c_n$", "thm:mirror"),
        ):
            self.change(old, new, say=f"{label}: another formula")

    # --- keys, bare numbers, includes, and mutated fixtures
    def test_unknown_key_and_unreadable_and_bare_numbers(self):
        self.change("counts.2.free_strengths}", "counts.99.free_strengths}", say="no number with this key")
        self.change("counts.2.free_strengths}", "counts.2}", say="group")
        self.change("{0.61237}", "{about 0.612}", say="cannot read")
        for bare in ("0.501", r"$10^{-7}$", r"$3\times10^{8}$", "19,682", "1024", r"$\frac{17}{32}$", "17/32"):
            found = defects(STUB.replace("nothing here is a computed result", f"nothing here is {bare}"))
            self.assertTrue(any("has no key" in d for d in found), bare)
        self.change(r"\val{atom.hydrogen.gravity_reads_MeV}{938.783}", "938.783", say="has no key")
        self.change("The page number 144 of a reference \\cite{a} is listed as allowed (see Section~\\ref{sec:one}).", "", say="does not print it")
        self.change(r"\val{counts.6.free_strengths}{0}", "zero", count=-1, say="has to print")
        self.change(r"\val{mirror.count_2.sign}{-1}", "minus one", say="has to print")

    def test_included_sections_and_line_tracking(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "sections"))
            with open(os.path.join(d, "sections", "s1.tex"), "w", encoding="utf-8") as f:
                f.write("Line one\nWrong mirror sign $\\val{mirror.count_4.sign}{-1}$.\n")
            with open(os.path.join(d, "main.tex"), "w", encoding="utf-8") as f:
                f.write(STUB.replace(r"\begin{thebibliography}", "\\input{sections/s1}\n\\begin{thebibliography}"))
            found = defects(cp.read_source(os.path.join(d, "main.tex")))
            self.assertTrue(any(os.path.join("sections", "s1.tex") + ":2" in x and "mirror.count_4.sign" in x for x in found), found)

    def test_mutated_fixtures_caught_under_unchanged_manuscript(self):
        for path, patch in (
            ("mirror.count_2.sign", {"value": 1, "exact": "1"}),
            ("deflection.angles.30.count_8", {"value": 0.62}),
            ("atom.charges.up", {"value": 1.0, "exact": "1"}),
            ("self_action.tables_of_three_kinds.pass", {"value": 21, "exact": "21"}),
            ("measured.atom_neutrality.limit", {"value": 1e-18}),
        ):
            bad = copy.deepcopy(NUMBERS)
            cp.look_up(bad, path).update(patch)
            self.assertTrue(any(path in d for d in defects(STUB, bad)), path)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "main.tex")
            with open(p, "w", encoding="utf-8") as f:
                f.write(STUB)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code0 = cp.main(["--paper", p, "--map", os.path.join(HERE, "stub_map.json"), "--numbers", os.path.join(ROOT, FILE)])
            self.assertEqual(code0, 0, out.getvalue())
            with open(p, "w", encoding="utf-8") as f:
                f.write(STUB.replace("{0.61237}", "{0.61238}"))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code1 = cp.main(["--paper", p, "--map", os.path.join(HERE, "stub_map.json"), "--numbers", os.path.join(ROOT, FILE)])
            self.assertEqual(code1, 1, out.getvalue())


class ReadmeConsistency(unittest.TestCase):
    """verifies key quantitative claims and filenames printed in README.md against fixtures.json"""

    def test_readme_numbers_and_files(self):
        with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
            text = f.read()
        # Every script and json file referenced in README exists (except generated fixtures.json)
        for name in re.findall(r"`((?:tests/)?\w+\.(?:py|json))`", text):
            self.assertTrue(os.path.isfile(os.path.join(ROOT, name)) or name == "fixtures.json", name)
        # Every CLI option referenced exists in reproduce.py
        with open(os.path.join(ROOT, "reproduce.py"), encoding="utf-8") as f:
            rep = f.read()
        for opt in set(re.findall(r"(?<![\w-])--[a-z][a-z-]+", text)):
            self.assertIn(f'"{opt}"', rep)
        # Exact counts match fixtures.json
        self.assertIn(f"All {NUMBERS['meta']['tests']['passed']} engine tests", text)
        self.assertIn(f"{NUMBERS['counts']['acts']['all']['value']} three-end acts", text)
        self.assertIn(f"{NUMBERS['self_action']['tables_of_three_kinds']['tried']['value']:,}", text)
        self.assertIn(f"`{NUMBERS['self_action']['tables_of_three_kinds']['pass']['value']}` pass", text)
        self.assertIn(f"`{NUMBERS['self_action']['tables_of_three_kinds']['compact_so3']['value']}` compact", text)
        self.assertIn(f"`{NUMBERS['self_action']['tables_of_three_kinds']['split_sl2r']['value']}` split", text)
        self.assertIn(f"`{NUMBERS['self_action']['tables_of_three_kinds']['degenerate_solvable']['value']}` degenerate", text)
        self.assertIn(f"`{NUMBERS['self_action']['impostors']['mixture']['own_strength_squared']['exact']}`", text)
        self.assertIn(f"`{NUMBERS['self_action']['impostors']['mixture']['strength_in_the_weight']['exact']}`", text)
        self.assertIn(f"`{NUMBERS['atom']['hydrogen']['gravity_reads_MeV']['value']:.3f}` MeV", text)
        self.assertIn("`2.2687e39`", text)
        self.assertNotIn("\u2014", text)


@unittest.skipUnless(MANUSCRIPT and REAL_PLAN.get("strict_structure", True), "real manuscript not locked yet")
class RealManuscriptMutations(unittest.TestCase):
    """when paper/main.tex is locked in paper_map.json, mutates every printed number, every table cell, and every formula sign/digit"""

    @classmethod
    def setUpClass(cls):
        cls.tex = cp.read_source(MANUSCRIPT)
        cls.plan = REAL_PLAN

    def test_every_printed_number_mutated_is_caught(self):
        start = cp.body_start(self.tex)
        missed = []
        tried = 0
        for key, shown, _, _ in cp.values_in(self.tex, start):
            leaf = cp.look_up(NUMBERS, key)
            if isinstance(leaf, dict) and "text" in leaf:
                continue
            digit = re.search(r"\d(?=\D*$)", shown)
            wrongs = []
            if digit:
                wrongs.append(shown[:digit.start()] + str((int(digit[0]) + 5) % 10) + shown[digit.end():])
            v = leaf.get("value") if isinstance(leaf, dict) else leaf
            if v not in (0, None, [0, 0]) and "<" not in shown and r"\le" not in shown and not re.search(r"\\(ln|pi|sqrt)", shown):
                wrongs.append(shown.replace("-", "", 1) if re.match(r"[\s${]*-", shown) else "-" + shown.strip("$"))
            for r1, r2 in (("<", ">"), (r"\le", r"\ge"), (r"\ge", r"\le")):
                if r1 in shown:
                    wrongs.append(shown.replace(r1, r2))
            tried += len(wrongs)
            missed += [(key, shown, w) for w in wrongs if cp.compare(key, w, NUMBERS) is None]
        self.assertEqual(missed, [])
        self.assertGreater(tried, 300)

    def _table_defects(self, text, name):
        alone = name.startswith("after ")
        short = name.split(",")[0]
        whole = "\\label{" + short[6:] + "}" + text if alone else "\\begin{table}" + text + "\\end{table}"
        return cp.check_tables(whole, NUMBERS, {short: self.plan["tables"][name]}, strict=True)[0]

    def test_every_table_cell_mutated_is_caught(self):
        """swaps neighboring rows, swaps neighboring cells, and empties every non-empty cell across all mapped tables"""
        plan, missed, tried = self.plan["tables"], [], 0
        for name, t in cp.tables_in(self.tex).items():
            if name not in plan:
                continue
            text, rows = cp.flat_matrices(t["text"]), [r["raw"].strip() for r in t["rows"]]
            self.assertEqual(self._table_defects(text, name), [], name)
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
        self.assertGreater(tried, 200)

    def test_every_table_caption_and_preamble_macro_mutated_is_caught(self):
        # Preamble \val negation must fail on the real manuscript
        self.assertIn(r"\newcommand{\val}[2]{#2}", self.tex)
        tampered = self.tex.replace(r"\newcommand{\val}[2]{#2}", r"\newcommand{\val}[2]{-#2}", 1)
        self.assertTrue(any("pass #2 unchanged" in d for d in cp.check(tampered, NUMBERS, self.plan)[0]))
        # Mutating any mapped table caption (e.g. swapping tags or altering a word) must fail
        captions = self.plan.get("captions", {})
        self.assertGreaterEqual(len(captions), 1)
        for name, t in cp.tables_in(self.tex).items():
            if name not in captions:
                continue
            m = re.search(r"\\caption(?:\s*\[[^\]]*\])?\s*\{", t["text"])
            self.assertIsNotNone(m, name)
            mut_text = t["text"][:m.end()] + "ALTERED " + t["text"][m.end():]
            whole = "\\begin{table}" + mut_text + "\\end{table}"
            defects_cap = cp.check_tables(whole, NUMBERS, {name: self.plan["tables"][name]}, strict=True, captions={name: captions[name]})[0]
            self.assertTrue(any("caption changed" in d for d in defects_cap), f"{name}: {defects_cap}")

        # Mutating any mapped figure caption or figure filename must fail on the real manuscript
        fig_captions = self.plan.get("figure_captions", {})
        fig_files = self.plan.get("figure_files", {})
        self.assertGreaterEqual(len(fig_captions), 1)
        for name, fig in cp.figures_in(self.tex).items():
            if name not in fig_captions:
                continue
            m = re.search(r"\\caption(?:\s*\[[^\]]*\])?\s*\{", fig["text"])
            self.assertIsNotNone(m, name)
            mut_text = fig["text"][:m.end()] + "ALTERED " + fig["text"][m.end():]
            whole = "\\begin{figure}" + mut_text + "\\end{figure}"
            defects_fig = cp.check_figures(whole, NUMBERS, captions={name: fig_captions[name]}, strict=True)[0]
            self.assertTrue(any("figure caption changed" in d for d in defects_fig), f"{name}: {defects_fig}")
            if name in fig_files and fig["graphics"]:
                mut_file = fig["text"].replace(fig["graphics"][0], "wrong_figure.pdf", 1)
                whole_f = "\\begin{figure}" + mut_file + "\\end{figure}"
                defects_file = cp.check_figures(whole_f, NUMBERS, files={name: fig_files[name]}, strict=True)[0]
                self.assertTrue(any("figure file changed" in d for d in defects_file), f"{name}: {defects_file}")
        # Swapping two defined citations on the real manuscript must be caught when citations are locked
        if self.plan.get("citations"):
            sec_name, sec_keys = next(iter(self.plan["citations"].items()))
            other_key = next((k for ks in self.plan["citations"].values() for k in ks if k != sec_keys[0]), None)
            if other_key:
                mut_cite = self.tex.replace(f"\\cite{{{sec_keys[0]}}}", f"\\cite{{{other_key}}}", 1)
                if mut_cite != self.tex:
                    self.assertTrue(any("citations in" in d for d in cp.check(mut_cite, NUMBERS, self.plan)[0]))

    def test_every_formula_sign_and_digit_mutated_is_caught(self):
        """flips every +, -, =, <, > and increments every digit in every displayed formula and theorem statement"""
        tex, start, missed, tried = self.tex, cp.body_start(self.tex), [], 0
        self.assertEqual(cp.check_formulas(tex, self.plan, strict=True)[0], [])
        no_formula = re.compile(r"\\label\s*\{[^}]*\}|\\\\\s*\[[^\]]*\]|\\(?:c?ref|eqref|cite\w*)\s*\{[^}]*\}|\\(?:begin|end)\s*\{[^}]*\}(?:\[[^\]]*\])?")
        for places, read in ((cp.DISPLAY, cp.formulas_in), (cp.STATEMENT, cp.statements_in)):
            for m in places.finditer(tex, start):
                text = m[0]
                skip = {i for x in no_formula.finditer(text) for i in range(*x.span())} | {i for *_, a, b in cp.values_in(text) for i in range(a, b)}
                inside = (range(len(text)) if places is cp.DISPLAY
                          else [i for x in re.finditer(r"(?<!\\)\$.+?(?<!\\)\$", cp.DISPLAY.sub(lambda d: " " * len(d[0]), text), re.S) for i in range(*x.span())])
                want, first = [f["text"] for f in read(text).values()], True
                for i in inside:
                    other = {"+": "-", "-": "+", "=": "<", "<": ">", ">": "<"}.get(text[i]) or (str((int(text[i]) + 1) % 10) if text[i].isdigit() else None)
                    if i in skip or not other:
                        continue
                    tried += 1
                    wrong = text[:i] + other + text[i + 1:]
                    noticed = [f["text"] for f in read(wrong).values()] != want
                    if first:
                        noticed = noticed and len(cp.check_formulas(tex[:m.start()] + wrong + tex[m.end():], self.plan, strict=True)[0]) > 0
                        first = False
                    if not noticed:
                        missed.append(text[max(0, i - 20):i + 20])
        self.assertEqual(missed, [])
        self.assertGreater(tried, 400)


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} manuscript checker mutation tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
