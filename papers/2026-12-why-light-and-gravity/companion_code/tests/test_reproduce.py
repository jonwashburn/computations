"""Tests every refusal gate of reproduce.py and every mutation of fixture comparisons.

    python3 tests/test_reproduce.py
"""
from __future__ import annotations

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


class RefusalGates(unittest.TestCase):
    """every invalid invocation must exit 2 with REFUSED: before writing anything"""

    def setUp(self):
        self.keep = tempfile.TemporaryDirectory()
        self.package = os.path.join(self.keep.name, "package")
        self.new = os.path.join(self.keep.name, "new")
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
        r = subprocess.run(
            [sys.executable, "-B", *python, os.path.join(self.package, "reproduce.py"), "--from-scratch", target or self.new, *args],
            capture_output=True,
            text=True,
            env=clean,
        )
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertTrue(r.stdout.startswith("REFUSED:"), r.stdout + r.stderr)
        self.assertIn(say, r.stdout)
        if target is None:
            self.assertFalse(os.path.exists(self.new), "something was written although the run was refused")

    def test_optimized_python_refused(self):
        self.refused("switches the checks off", "--without-paper", python=("-O",))
        self.refused("switches the checks off", "--without-paper", python=("-OO",))
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "1"})
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "2"}, python=("-E",))

    def test_cached_or_nonempty_target_refused(self):
        full = os.path.join(self.keep.name, "full")
        os.makedirs(os.path.join(full, "out"))
        self.refused("already holds something", "--without-paper", target=full)
        a_file = os.path.join(self.keep.name, "file")
        with open(a_file, "w", encoding="utf-8") as f:
            f.write("x")
        self.refused("already holds something", "--without-paper", target=a_file)

    def test_target_inside_package_refused(self):
        self.refused("inside the package", "--without-paper", target=os.path.join(self.package, "out"))
        self.refused("inside the package", "--without-paper", target=self.package)

    def test_tampered_package_refused(self):
        self.write("extra.json", "{}")
        self.refused("extra.json is not listed", "--without-paper")
        os.remove(os.path.join(self.package, "extra.json"))
        self.write("check_paper.py", "\n", mode="a")
        self.refused("check_paper.py was changed", "--without-paper")
        os.remove(os.path.join(self.package, "check_paper.py"))
        self.refused("check_paper.py is missing", "--without-paper")
        self.write("SHA256SUMS", "bad line\n")
        self.refused("SHA256SUMS cannot be read", "--without-paper")
        os.remove(os.path.join(self.package, "SHA256SUMS"))
        self.refused("SHA256SUMS is missing", "--without-paper")

    def test_system_noise_ignored_but_stray_files_refused(self):
        for folder in ("__pycache__", ".pytest_cache"):
            os.makedirs(os.path.join(self.package, folder))
        for n in (".DS_Store", "._check_paper.py", "__pycache__/check_paper.pyc", ".pytest_cache/README.md"):
            self.write(n, "x")
        self.refused("no manuscript beside this folder")
        self.write("_check_paper.py", "x")
        self.refused("_check_paper.py is not listed")

    def test_missing_or_broken_manuscript_refused(self):
        self.refused("no manuscript beside this folder")
        self.refused("cannot be read", "--paper", os.path.join(self.keep.name, "none.tex"))
        half = os.path.join(self.keep.name, "main.tex")
        with open(half, "w", encoding="utf-8") as f:
            f.write(r"\input{missing_section}")
        self.refused("which is not there", "--paper", half)

    def test_zero_precomputed_files_in_copy_list(self):
        for n in rp.PROGRAMS + rp.TESTS:
            self.assertFalse(n.startswith("published") or n.endswith(".csv") or "fixtures.json" in n or "TESTS.txt" in n or "PAPER_KEYS.txt" in n, n)


class FixtureDifferences(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        place = next(p for p in ("out", "published") if os.path.isfile(os.path.join(ROOT, p, "fixtures.json")))
        with open(os.path.join(ROOT, place, "fixtures.json"), encoding="utf-8") as f:
            cls.numbers = json.load(f)

    def test_identical_and_tiny_machine_rounding(self):
        self.assertEqual(rp.differences(copy.deepcopy(self.numbers), self.numbers), [])
        new = copy.deepcopy(self.numbers)
        cp.look_up(new, "deflection.angles.30.count_8")["value"] *= 1 + 1e-14
        new["marks"]["sky"]["rows"][3][4] *= 1 - 2e-15
        self.assertEqual(rp.differences(new, self.numbers), [])

    def test_every_fixture_mutation_is_caught(self):
        def change(key, **leaf):
            return lambda n: cp.look_up(n, key).update(leaf)

        def drop(key):
            head, last = key.rsplit(".", 1)
            return lambda n: cp.look_up(n, head).pop(last)

        def cell(table, row, col, val):
            return lambda n: cp.look_up(n, table)["rows"][row].__setitem__(col, val)

        damages = {
            "sign flip": change("mirror.count_2.sign", value=1),
            "exact string changed": change("atom.charges.up", exact="1/3"),
            "complex imaginary sign": change("faint.count_2_charges.reference_1", value=[-122794 / 591435, -783412 / 591435]),
            "9th digit drift": change("atom.pull_ratio.electron_and_proton", value=self.numbers["atom"]["pull_ratio"]["electron_and_proton"]["value"] * (1 + 1e-9)),
            "zero made nonzero": change("atom.electron_plus_proton", value=1e-9),
            "integer count off by 1": change("self_action.tables_of_three_kinds.pass", value=21),
            "provenance tag altered": change("measured.atom_neutrality.limit", tag="[Calculated]"),
            "text verdict altered": change("counts.6.long_range", text="yes"),
            "NaN injected": change("deflection.angles.60.count_8", value=float("nan")),
            "missing leaf": drop("counts.4.mirror_sign"),
            "extra leaf": lambda n: n["mirror"].update(count_10=1),
            "missing table row": lambda n: n["marks"]["sky"]["rows"].pop(),
            "swapped table rows": lambda n: n["deflection"]["curve"]["rows"].reverse(),
            "swapped headings": lambda n: n["shift_clause"]["switches"]["columns"].reverse(),
            "single table cell": cell("marks.sky", 5, 3, 9.99),
            "zero in 180 deg row perturbed to 1e-10": cell("deflection.curve", -1, 3, 1e-10),
            "bool for int": change("counts.4.free_strengths", value=True),
            "citation altered": change("measured.atom_neutrality.limit", source="unknown"),
        }
        for name, damage in damages.items():
            new = copy.deepcopy(self.numbers)
            damage(new)
            self.assertTrue(rp.differences(new, self.numbers), f"not noticed: {name}")

    def test_count_tags(self):
        untagged = []
        tags = rp.count_tags(self.numbers, untagged=untagged)
        self.assertEqual(untagged, [])
        self.assertEqual(tags.get("[Calculated]"), 765)
        self.assertEqual(tags.get("[Model input / derived bound]"), 520)
        # Numeric siblings alongside a column-tagged table must NOT be skipped
        sib_untagged = []
        rp.count_tags({"rows": [[1]], "columns": ["x"], "column_tags": ["[Calculated]"], "extra_sibling": 99}, untagged=sib_untagged)
        self.assertEqual(sib_untagged, [99])
        # Vocabulary and row-shape guards must reject unknown tags and mismatched table rows
        self.assertRaises(ValueError, rp.count_tags, {"tag": "unrecognized", "value": 5})
        self.assertRaises(ValueError, rp.count_tags, {"rows": [[1, 2]], "column_tags": ["[Calculated]"]})
        self.assertRaises(ValueError, rp.count_tags, {"rows": [[1]], "columns": ["a", "b"], "column_tags": ["[Calculated]"]})


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} reproduction gate tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
