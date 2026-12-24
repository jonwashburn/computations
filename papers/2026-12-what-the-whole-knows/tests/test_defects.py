"""Separate notation changes from changes that violate numerical identities."""
import copy
import json
import unittest
from unittest.mock import patch

import check_paper
from check_paper import DISPLAYS, PAPER, check, coordinate
from compare import compare, expected
from reference import CASES, PAIRS, T, TRIPLES, controls, derive, permutation, vector, view


class PaperTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = derive()
        cls.tex = PAPER.read_text(encoding="utf-8")
        check(cls.tex, cls.model)

    def mutate(self, old, new, reason):
        self.assertIn(old, self.tex)
        with self.assertRaisesRegex(ValueError, reason):
            check(self.tex.replace(old, new, 1), self.model)

    def test_signs(self):
        for before, after in [
            ("j-1}", "j+1}"), ("a-b-c+1,", "a+b-c+1,"),
            ("w-u).", "u-w)."), ("a+b-(c-b-1)", "a+b+(c-b-1)"),
            ("a+b=k_p", "a-b=k_p"), (r"v_{c-b-1}",r"v_{c+b-1}"),
            ("t+j+1,t-j-1", "t+j-1,t-j+1"),
        ]:
            with self.subTest(before=before):
                self.mutate(before, after, "display")

    def test_missing_quantifier_or_spectator(self):
        self.mutate("for every }v", "for some }v", "display implements")
        self.mutate("H_p s_t", "H_{p,t} s_t", "display uniform")
        self.mutate("K s_t", "K_t s_t", "display readout")

    def test_control_and_product_order(self):
        self.mutate("G_{CA}Ev=EXv", "G_{CA}REv=EXv", "display quiet")
        self.mutate(r"\ket v_C", r"\ket v_B", "display both")

    def test_comparisons(self):
        for operator in (r"\ne ", r"\le ", r"\ge ", "<", ">"):
            self.mutate("m=k_p}", "m"+operator+"k_p}", "display retained")

    def test_paired_formula_mutations(self):
        # Change both the manuscript and its notation template. The text
        # comparison must now pass, letting the finite evaluation see the edit.
        for label, before, after, reason in [
            ("code", "b-a", "a-b", "code"),
            ("code", "a+b+c=0", "a+b+c=1", "code"),
            ("code", r"q\,", r"\tfrac13\,", "code prefactor"),
            ("uniform", "H_p s_t", "H_p s_0", "uniform slice mismatch"),
            ("cycle", "j+1", "j-1", "cycle direction"),
            ("implements", "G_p Ev", "G_p REv", "implements columns"),
            ("chart", "w-u", "u-w", "chart"),
            ("slice", "t+j+1", "t+j-1", "uniform or slice"),
            ("quiet", "G_{CA}Ev", "G_{CA}REv", "quiet columns"),
            ("both", "D G_p R E", "D G_p E", "both factors"),
            ("both", r"\ket f_B\otimes\ket v_C", r"\ket f_C\otimes\ket v_B", "both factors"),
            ("mark", "a-b-c+1", "a-b+c+1", "mark"),
            ("retained", r"q\,", r"\tfrac13\,", "retained prefactor"),
            ("retained", "c-b-1", "c-b+1", "mark"),
            ("retained", "m=k_p", "m=k_p+1", "retained predicate"),
            ("retained", "m=k_p", r"m\ne k_p", "retained predicate"),
            ("decoder", "a+b-(c-b-1)", "a+b+(c-b-1)", "decoder"),
            ("decoder", "{AB}", "{BC}", "decoder spectator changed"),
            ("decoder", "{BC}", "{CA}", "decoder depends on spectator"),
            ("readout", "K s_t", "I s_t", "readout weights"),
            ("readout", "^2", "^4", "readout weights"),
            ("flat", r"\tfrac13", r"\tfrac19", "flat prefactor"),
            ("flat", "a-b-c+1=k_p", "a-b-c-1=k_p", "flat predicate"),
            ("impulse", r"q\,", r"\tfrac13\,", "impulse prefactor"),
            ("impulse", "a+b=k_p", "a-b=k_p", "impulse"),
            ("impulse", "c=b+1", "c=b-1", "impulse"),
        ]:
            with self.subTest(label=label, edit=after):
                marker = r"\label{eq:" + label + "}" if label not in ("uniform", "slice") else r"\["
                head, sep, tail = self.tex.partition(marker)
                self.assertIn(before, tail)
                self.assertIn(before, DISPLAYS[label])
                changed = head + sep + tail.replace(before, after, 1)
                new_template = DISPLAYS[label].replace(before, after, 1)
                with patch.dict(DISPLAYS, {label: new_template}):
                    check_paper.displays(changed)
                    with self.assertRaisesRegex(ValueError, "^"+reason+"$"):
                        check(changed, self.model)

    def test_paired_inline_mutations(self):
        for old, new, reason in [
            (r"q=1/\sqrt{3}", r"q=1/\sqrt{2}", "column normalization from q"),
            ("3q^2=1", "2q^2=1", "stated normalization"),
        ]:
            with patch.object(check_paper, "INLINE", check_paper.INLINE.replace(old, new)):
                self.mutate(old, new, reason)

    def test_wrong_caption_same_formula_elsewhere(self):
        self.mutate(r"support for $v=\ket0$", r"support for $v=\ket1$", "table example caption")
        self.mutate(r"concentrate their norm at $(j,-j,0)$",
                    r"concentrate their norm at $(j,j,0)$", "inline occurrence count")

    def test_precision(self):
        self.mutate("$1/9$", "$0.111$", "inline")
        self.mutate("$1/3$", "$1/9$", "table example caption")
        self.mutate("1/\\sqrt{3}", "1/\\sqrt{2}", "inline")
        self.mutate(r"\tfrac13", r"\tfrac19", "display flat")
        self.mutate("s_t)(y)|^2", "s_t)(y)|^3", "display readout")

    def test_swapped_rows(self):
        for table in ("example", "shifts"):
            tail = self.tex.split(r"\label{tab:"+table+"}")[1]
            a, b = tail.split(r"\midrule")[1].strip().splitlines()[:2]
            self.mutate(a+"\n"+b, b+"\n"+a, f"table {table}")

    def test_table_headings_and_figure(self):
        self.mutate(r"$\Delta b$", r"$\Delta a$", "table shifts")
        self.mutate("$001$", "$01$", "table example")
        self.mutate("2/100/110/120", "2/110/100/120", "diagram terms")
        self.mutate(r"{c\gets c-b-1}", r"{c\gets c-b+1}", "diagram operations")

    def test_extra_formula(self):
        self.mutate(r"\end{abstract}", r"\end{abstract}\[0=1\]", "unnumbered")
        self.mutate(r"\end{abstract}", r"\end{abstract}$$0=1$$", "unmapped")

    def test_no_execution_in_tex(self):
        with self.assertRaisesRegex(ValueError, "address"):
            coordinate("f(a)", dict(a=1))

    def test_changed_column_unchanged_paper(self):
        corrupt = copy.deepcopy(self.model)
        corrupt["paths"]["CA"][True][-1][2, 0, 0] = 1
        with self.assertRaisesRegex(ValueError, "both"):
            check(self.tex, corrupt)


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = derive()
        cls.target = expected(cls.model)

    def setUp(self):
        # Mimic the shape and number types received from the JS process.
        self.observed = json.loads(json.dumps(
            {**self.target, "positions": list(range(27))}, default=float))

    def test_exact_fixture(self):
        self.assertEqual(compare(self.target, self.observed)["max_abs_error"], 0)

    def test_outside_promise_and_phase(self):
        omitted, phase = controls(self.model)
        self.assertEqual(omitted[0], vector(self.model["paths"]["BC"][True][0], CASES["flat"]))
        self.assertEqual([str(phase[p]) for p in PAIRS], ["0", "1/9", "1/9"])
        self.observed["omitted"][0][0][0] += 0.1
        with self.assertRaisesRegex(ValueError, "omitted"):
            compare(self.target, self.observed)

    def test_conjugated_relative_phase_same_probabilities(self):
        v = self.observed["cases"]["phase"]["trials"][1]["recovered"]["v"]
        self.assertNotEqual(v[1][1], 0)
        v[1][1] *= -1
        with self.assertRaisesRegex(ValueError, "recovered"):
            compare(self.target, self.observed)

    def test_leaking_actor_in_control(self):
        r = self.observed["cases"]["flat"]["trials"][0]["recovered"]
        r["k"] = 0
        with self.assertRaisesRegex(ValueError, "recovered"):
            compare(self.target, self.observed)

    def test_missing_and_nonfinite(self):
        for bad in [None, True, float("nan"), float("inf"), 1.5e-12]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    compare([0.0], [bad])
        with self.assertRaisesRegex(ValueError, "shape"):
            compare([0.0], [])

    def test_colliding_permutation(self):
        with self.assertRaisesRegex(ValueError, "permutation"):
            permutation(TRIPLES, [TRIPLES[0]]*27)

    def test_direct_is_not_mixed(self):
        trial = self.observed["cases"]["flat"]["trials"][1]["frames"][0]
        trial["mixed"] = trial["direct"]
        with self.assertRaisesRegex(ValueError, "mixed"):
            compare(self.target, self.observed)

    def test_no_blanket_blindness(self):
        for k, actor in enumerate(PAIRS):
            s = vector(self.model["paths"][actor][True][0], CASES["zero"])
            p = view(s, "AB", False)
            self.assertEqual([i for i in T if sum(p[3*a+(i-a)%3] for a in T)], [k])


if __name__ == "__main__":
    unittest.main()
