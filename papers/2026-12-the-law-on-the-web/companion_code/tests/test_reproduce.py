"""Runs reproduce.py in every way that has to be refused, and damages one set of numbers against the other.

    python3 tests/test_reproduce.py
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.dont_write_bytecode = True
import check_paper as cp  # noqa: E402
import reproduce as rp  # noqa: E402


def folder():
    """a folder for temporary files. Where nothing can be written the test is left out, and it says so"""
    try:
        return tempfile.TemporaryDirectory()
    except OSError as e:
        raise unittest.SkipTest(f"no folder for temporary files: {e}") from None


class Refusals(unittest.TestCase):
    """a small package with a list of checksums of its own; every run below has to stop before it computes or writes anything"""

    def setUp(self):
        self.keep = folder()
        self.package, self.new = os.path.join(self.keep.name, "package"), os.path.join(self.keep.name, "new")
        os.makedirs(self.package)
        for n in ("reproduce.py", "check_paper.py"):
            shutil.copyfile(os.path.join(ROOT, n), os.path.join(self.package, n))
        self.write("SHA256SUMS", "".join(f"{rp.sha256(os.path.join(self.package, n))}  {n}\n" for n in ("check_paper.py", "reproduce.py")))

    def tearDown(self):
        self.keep.cleanup()

    def write(self, name, text, mode="w"):
        with open(os.path.join(self.package, name), mode, encoding="utf-8") as f:
            f.write(text)

    def start(self, *args, python=(), env=None):
        clean = {k: v for k, v in os.environ.items() if k != "PYTHONOPTIMIZE"}
        clean.update(env or {})
        return subprocess.run([sys.executable, "-B", *python, os.path.join(self.package, "reproduce.py"), *args], capture_output=True, text=True, env=clean)

    def refused(self, say, *args, python=(), env=None, target=None, where=None):
        r = self.start(*(where or ("--from-scratch", target or self.new)), *args, python=python, env=env)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("REFUSED:"), r.stdout + r.stderr)
        self.assertIn(say, r.stdout)
        if target is None:
            self.assertFalse(os.path.exists(self.new), "something was written although the run was refused")

    def test_optimized_python(self):
        self.refused("switches the checks off", "--without-paper", python=("-O",))
        self.refused("switches the checks off", "--without-paper", python=("-OO",))
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "1"})
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "2"}, python=("-E",))

    def test_earlier_results(self):
        full = os.path.join(self.keep.name, "full")
        os.makedirs(os.path.join(full, "out"))
        self.refused("already holds something", "--without-paper", target=full)
        a_file = os.path.join(self.keep.name, "file")
        with open(a_file, "w", encoding="utf-8") as f:
            f.write("x")
        self.refused("already holds something", "--without-paper", target=a_file)

    def test_a_folder_that_cannot_be_made(self):
        a_file = os.path.join(self.keep.name, "file")
        with open(a_file, "w", encoding="utf-8") as f:
            f.write("x")
        self.refused("use --without-writing", "--without-paper", target=os.path.join(a_file, "new"))

    def test_without_writing(self):
        """the run that writes nothing, with small programs in place of the real ones: it passes, it fails when one of them fails, and the folder stays as it was"""
        names = ["build_fixtures.py", "tests/test_formulas.py", "tests/test_check_paper.py", "tests/test_programs.py"]
        os.makedirs(os.path.join(self.package, "tests"))

        def small(**ends):
            for n in names:
                self.write(n, f"import sys\nprint('this is', {n!r}, sys.argv[1:])\nsys.exit({ends.get(os.path.basename(n)[:-3], 0)})\n")
            self.write("SHA256SUMS", "".join(f"{rp.sha256(os.path.join(self.package, n))}  {n}\n" for n in sorted(names + ["check_paper.py", "reproduce.py"])))
            before = {n: rp.sha256(os.path.join(self.package, n)) for n in rp.files_in(self.package)}
            r = self.start("--without-writing", "--without-paper")
            self.assertEqual({n: rp.sha256(os.path.join(self.package, n)) for n in rp.files_in(self.package)}, before)
            self.assertEqual(sorted(os.listdir(self.keep.name)), ["package"])
            return r.returncode, r.stdout.strip().split("\n")
        code, lines = small()
        self.assertEqual((code, lines[-1][:22]), (0, "PASSED WITHOUT WRITING"), lines)
        for n in names:
            self.assertTrue(any(x.startswith("PASS") and f"this is {n}" in x for x in lines), n)
        self.assertTrue(any("['--compare', 'published/fixtures.json']" in x.replace(os.sep, "/") for x in lines), lines)
        self.assertTrue(any(x.startswith("NOTE  nothing was written") and "manuscript was not compared" in x for x in lines), lines)
        for n in names:
            code, lines = small(**{os.path.basename(n)[:-3]: 1})
            self.assertEqual((code, lines[-1][:6]), (1, "FAILED"), lines)
        self.refused("switches the checks off", "--without-paper", python=("-O",), where=("--without-writing",))
        self.refused("no manuscript beside this folder", where=("--without-writing",))
        self.write("numbers.json", "{}")
        self.refused("numbers.json is not listed", "--without-paper", where=("--without-writing",))
        self.assertEqual(self.start("--without-writing", "--from-scratch", self.new).returncode, 2)          # one or the other
        self.assertEqual(self.start("--without-paper").returncode, 2)

    def test_a_folder_inside_the_package(self):
        self.refused("inside the package", "--without-paper", target=os.path.join(self.package, "out"))
        self.refused("inside the package", "--without-paper", target=self.package)

    def test_a_package_that_was_changed(self):
        self.write("numbers.json", "{}")
        self.refused("numbers.json is not listed", "--without-paper")
        os.remove(os.path.join(self.package, "numbers.json"))
        self.write("check_paper.py", "\n", mode="a")
        self.refused("check_paper.py was changed", "--without-paper")
        os.remove(os.path.join(self.package, "check_paper.py"))
        self.refused("check_paper.py is missing", "--without-paper")
        os.remove(os.path.join(self.package, "SHA256SUMS"))
        self.refused("SHA256SUMS is missing", "--without-paper")

    def test_what_a_system_adds_by_itself_does_not_count(self):
        for folder in ("__pycache__", ".pytest_cache"):
            os.makedirs(os.path.join(self.package, folder))
        for n in (".DS_Store", "._check_paper.py", "__pycache__/check_paper.pyc", ".pytest_cache/README.md"):
            self.write(n, "x")
        self.refused("no manuscript beside this folder")          # the package itself was accepted
        self.write("_check_paper.py", "x")
        self.refused("_check_paper.py is not listed")

    def test_no_manuscript(self):
        self.refused("no manuscript beside this folder")
        self.refused("cannot be read", "--paper", os.path.join(self.keep.name, "none.tex"))
        half = os.path.join(self.keep.name, "main.tex")
        with open(half, "w", encoding="utf-8") as f:
            f.write(r"\input{a_section_that_is_not_there}")
        self.refused("which is not there", "--paper", half)

    def test_nothing_that_was_computed_is_copied(self):
        for n in rp.PROGRAMS + rp.TESTS:
            self.assertFalse(n.startswith("published") or n.endswith(".csv") or "fixtures.json" in n or "TESTS.txt" in n, n)


class TwoSetsOfNumbers(unittest.TestCase):
    """the comparison of the new numbers with the published ones"""

    @classmethod
    def setUpClass(cls):
        place = next(p for p in ("out", "published") if os.path.isfile(os.path.join(ROOT, p, "fixtures.json")))
        with open(os.path.join(ROOT, place, "fixtures.json"), encoding="utf-8") as f:
            cls.numbers = json.load(f)

    def test_the_same_numbers(self):
        self.assertEqual(rp.differences(copy.deepcopy(self.numbers), self.numbers), [])

    def test_rounding_of_another_machine(self):
        new = copy.deepcopy(self.numbers)
        cp.look_up(new, "strength.g_unit_charge")["value"] *= 1 + 1e-14
        cp.look_up(new, "webs.real.worst_miss")["value"] *= 3
        self.assertEqual(rp.differences(new, self.numbers), [])

    def test_every_damage_is_noticed(self):
        def change(key, **leaf):
            return lambda n: cp.look_up(n, key).update(leaf)

        def drop(key):
            head, last = key.rsplit(".", 1)
            return lambda n: cp.look_up(n, head).pop(last)
        damages = {
            "a sign": change("asymmetry.law_90", value=7 / 9), "a fraction beside the right decimal": change("small_loop.sum", exact="3/31"),
            "the ninth digit of a small number": change("running.leptons_with_mass", value=self.numbers["running"]["leptons_with_mass"]["value"] * (1 + 1e-9)),
            "the tenth digit of a smaller one": change("strength.g_squared", value=self.numbers["strength"]["g_squared"]["value"] * (1 + 1e-10)),
            "a zero that is none": change("exchange.one_share_in.n_9.clock_price", value=1e-9),
            "a count": change("webs.exact.histories", value=18307), "a tag": change("strength.alpha_inverse", tag="[Calculated]"),
            "a text": change("exchange.kinds.turn.cost", text="-2<J<=0"), "a miss above the limit": change("webs.real.worst_miss", value=2e-9), "a limit": change("webs.real.bound", value=1e-6),
            "a miss below zero": change("webs.real.worst_miss", value=-1e-12), "a miss that is no number": change("webs.real.worst_miss", value=float("nan")), "a miss that is infinite": change("webs.real.worst_miss", value=float("inf")),
            "a miss that is a word": change("webs.real.worst_miss", value="small"), "the limit of a miss": change("webs.real.worst_miss", limit=1e-6), "the note of a miss": change("webs.real.worst_miss", note="exact"),
            "the tag of a miss": change("webs.real.worst_miss", tag="[Model input]"), "a difference between two zeros that is above its own limit": change("webs.real.without_size_worst_gap", value=2e-12),
            "a middle miss above its own limit": change("webs.real.median_miss", value=2e-12), "a miss of one exchange above its own limit": change("exchange.against_dirac.turn.worst_miss", value=2e-11),
            "the tolerance of a number": change("small_loop.sum", tol=1e-3), "the tolerance of a table": change("asymmetry.curve", tol=1e-3), "the note of a number": change("running.coefficient_electron", note="alpha / pi"),
            "not a number": change("strength.g_unit_charge", value=float("nan")), "a missing number": drop("running.coefficient_electron"), "one number more": lambda n: n["running"].update(extra=1),
            "a row less": lambda n: n["lit_loop"]["list"].pop(), "two rows exchanged": lambda n: n["lit_loop"]["class"].reverse(), "true for false": lambda n: n["break_it"]["add_all_histories"]["histories"]["w_y"].update(in_the_law=False)}
        for name, damage in damages.items():
            new = copy.deepcopy(self.numbers)
            damage(new)
            self.assertTrue(rp.differences(new, self.numbers), f"not noticed: {name}")


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
