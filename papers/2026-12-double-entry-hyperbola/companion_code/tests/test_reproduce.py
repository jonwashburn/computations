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


class Refusals(unittest.TestCase):
    """a small package with a list of checksums of its own; every run below has to stop before it computes or writes anything"""

    def setUp(self):
        self.keep = tempfile.TemporaryDirectory()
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

    def refused(self, say, *args, python=(), env=None, target=None):
        clean = {k: v for k, v in os.environ.items() if k != "PYTHONOPTIMIZE"}
        clean.update(env or {})
        r = subprocess.run([sys.executable, "-B", *python, os.path.join(self.package, "reproduce.py"), "--from-scratch", target or self.new, *args],
                           capture_output=True, text=True, env=clean)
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
        self.write("SHA256SUMS", "no list\n")
        self.refused("SHA256SUMS cannot be read", "--without-paper")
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

    def test_without_the_package_for_fifty_digits(self):
        """-S and -I leave out the folders in which mpmath is installed; a stand-in Python does that for every program it starts"""
        stand_in = os.path.join(self.keep.name, "python_without_mpmath")
        with open(stand_in, "w", encoding="utf-8") as f:
            f.write(f'#!/bin/sh\nexec "{sys.executable}" -I -S "$@"\n')
        os.chmod(stand_in, 0o755)
        if os.name != "posix" or subprocess.run([stand_in, "-c", "import mpmath"], capture_output=True).returncode == 0:
            self.skipTest("this Python cannot be started without mpmath")
        with open(os.path.join(self.package, "reproduce.py"), encoding="utf-8") as f:
            text = f.read()
        with open(os.path.join(self.package, "reproduce.py"), "w", encoding="utf-8") as f:
            f.write(text.replace("import argparse\n", f"import argparse\nimport sys\nsys.executable = {stand_in!r}\n", 1))
        self.write("SHA256SUMS", "".join(f"{rp.sha256(os.path.join(self.package, n))}  {n}\n" for n in ("check_paper.py", "reproduce.py")))
        self.refused("python3 -m pip install -r requirements.txt", "--without-paper")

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
        cp.look_up(new, "triangle.cases.r_3.phi_deg")["value"] *= 1 + 1e-14
        cp.look_up(new, "four_point.checks.gauge.worst_miss")["value"] = 3e-30
        cp.look_up(new, "surface.subtracting_form_misses_by")["value"] = 443.0892098500626          # a machine that rounds the other way
        new["curves"]["field"]["rows"][7][2] *= 1 - 2e-15
        self.assertEqual(rp.differences(new, self.numbers), [])

    def test_every_damage_is_noticed(self):
        def change(key, **leaf):
            return lambda n: cp.look_up(n, key).update(leaf)

        def drop(key):
            head, last = key.rsplit(".", 1)
            return lambda n: cp.look_up(n, head).pop(last)

        def scaled(key, factor):
            value = cp.look_up(self.numbers, key)["value"]
            return change(key, value=[x * factor for x in value] if isinstance(value, list) else value * factor)

        def cell(table, row, column, value):
            return lambda n: cp.look_up(n, table)["rows"][row].__setitem__(column, value)
        ring = self.numbers["winding"]["one_end"]["steps"]["rows"][5]
        damages = {
            "a sign": change("swap.examples.two.other_side_W", value=[0.75, 0.0]), "the sign of an exact fraction": change("swap.examples.two.other_side_W", exact=["3/4", "0"]),
            "a fraction beside the right decimal": change("surface.points.two.J", exact=["1/5", "0"]), "the way of a turn": change("winding.both_ends.total", value=[0.0, -6.283185307179586]),
            "the ninth digit of a small number": scaled("solar_tests.laws.cost_and_skew.redshift", 1 + 1e-9), "the tenth digit of an angle": scaled("triangle.cases.r_3.phi_deg", 1 + 1e-10),
            "a zero that is none": change("contours.turns.deg_60.price", value=1e-9), "a count": change("four_point.points_tested", value=17), "a tag": change("open.inverse_fine_structure", tag="[Calculated]"),
            "a range": change("contours.kinds.turn.J", text="-2 < J < 0"), "a miss above the limit": change("four_point.checks.bend.worst_miss", value=2e-14), "a limit": change("four_point.checks.bend.bound", value=1e-6),
            "a miss that is no number": change("four_point.checks.bend.worst_miss", value=None), "a rounded form that keeps its digits": change("surface.subtracting_form_misses_by", value=0.01),
            "not a number": change("triangle.cases.r_3.phi_deg", value=float("nan")), "a missing number": drop("mass_shell.cases.z_2.speed"), "one number more": lambda n: n["mass_shell"]["cases"].update(z_11=1),
            "a row less": lambda n: n["curves"]["field"]["rows"].pop(), "two rows exchanged": lambda n: n["curves"]["loops"]["rows"].reverse(), "a heading": lambda n: n["curves"]["field"]["columns"].reverse(),
            "a cell": cell("curves.field", 40, 4, 0.7615941559), "a sign in a cell": cell("winding.one_end.steps", 5, 2, [ring[2][0], -ring[2][1]]), "a word in a list": lambda n: n["contours"]["end_points"]["J_0"]["lies_on"]["list"].reverse(),
            "true for a number": change("winding.both_ends.laps", value=True), "a source": lambda n: n["solar_tests"]["inputs"]["GM"].update(source="somewhere")}
        for name, damage in damages.items():
            new = copy.deepcopy(self.numbers)
            damage(new)
            self.assertTrue(rp.differences(new, self.numbers), f"not noticed: {name}")

    def test_the_tags_are_counted(self):
        self.assertEqual(rp.count_tags({"a": {"value": 1.5, "tag": "[Calculated]", "tol": 1e-12}, "b": {"tag": "[Model input]", "tol": 1e-12, "rows": [[1, [2.0, 3.0]], ["x", 4]]}, "c": {"text": "J >= 0", "tag": "[Calculated]"}}),
                         {"[Calculated]": 1, "[Model input]": 4})


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
