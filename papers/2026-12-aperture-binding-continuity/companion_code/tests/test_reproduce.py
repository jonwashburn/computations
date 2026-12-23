"""Tests every refusal mode of reproduce.py and every defect detection path of differences().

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


class Refusals(unittest.TestCase):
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
            self.assertFalse(os.path.exists(self.new), "something was written despite refusal")

    def test_optimized_python_refused(self):
        self.refused("switches the checks off", "--without-paper", python=("-O",))
        self.refused("switches the checks off", "--without-paper", python=("-OO",))
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "1"})
        self.refused("switches the checks off", "--without-paper", env={"PYTHONOPTIMIZE": "2"}, python=("-E",))

    def test_existing_target_refused(self):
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
        self.write("SHA256SUMS", "malformed\n")
        self.refused("SHA256SUMS cannot be read", "--without-paper")
        os.remove(os.path.join(self.package, "SHA256SUMS"))
        self.refused("SHA256SUMS is missing", "--without-paper")

    def test_system_cruft_ignored_real_unlisted_refused(self):
        for folder in ("__pycache__", ".pytest_cache"):
            os.makedirs(os.path.join(self.package, folder))
        for n in (".DS_Store", "._check_paper.py", "__pycache__/check_paper.pyc"):
            self.write(n, "x")
        self.refused("no manuscript beside this folder")
        self.write("_unlisted.py", "x")
        self.refused("_unlisted.py is not listed")

    def test_missing_or_broken_manuscript_refused(self):
        self.refused("no manuscript beside this folder")
        self.refused("cannot be read", "--paper", os.path.join(self.keep.name, "none.tex"))
        half = os.path.join(self.keep.name, "main.tex")
        with open(half, "w", encoding="utf-8") as f:
            f.write(r"\input{missing_section}")
        self.refused("which is not there", "--paper", half)

    def test_no_precomputed_files_copied(self):
        for n in rp.PROGRAMS + rp.OPTIONAL_PROGRAMS + rp.TESTS:
            self.assertFalse(n.startswith("published") or n.endswith(".csv") or "fixtures.json" in n or "TESTS.txt" in n, n)


class FixtureDiffTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        place = next(p for p in ("out", "published") if os.path.isfile(os.path.join(ROOT, p, "fixtures.json")))
        with open(os.path.join(ROOT, place, "fixtures.json"), encoding="utf-8") as f:
            cls.numbers = json.load(f)

    def test_identical_fixtures_pass(self):
        self.assertEqual(rp.differences(copy.deepcopy(self.numbers), self.numbers), [])

    def test_machine_rounding_within_tolerance_passes(self):
        new = copy.deepcopy(self.numbers)
        cp.look_up(new, "aperture.history.after_10.share")["value"] *= 1 + 1e-14
        cp.look_up(new, "aperture.double_entry.agrees.worst_miss")["value"] = 5e-40
        new["curves"]["even"]["rows"][10][1] *= 1 - 2e-15
        self.assertEqual(rp.differences(new, self.numbers), [])

    def test_every_damage_caught(self):
        def change(key, **leaf):
            return lambda n: cp.look_up(n, key).update(leaf)

        def drop(key):
            head, last = key.rsplit(".", 1)
            return lambda n: cp.look_up(n, head).pop(last)

        damages = {
            "sign flip": change("aperture.history.after_10.share", value=-0.803360764114097),
            "swapped decoy score": change("binding.k2049.lockstep", value=683 / 4100, exact="683/4100"),
            "wrong exact fraction": change("binding.k2049.reference", exact="683/4101"),
            "flipped takes_part": change("continuity.table.witness.takes_part", text="no"),
            "swapped dead_wire takes_part": change("continuity.table.dead_wire.takes_part", text="yes"),
            "wrong provenance tag": change("binding.theta", tag="[Calculated]"),
            "tol drift (2e-12 vs 1e-12)": change("aperture.history.after_10.share", tol=2e-12),
            "miss exceeding bound": change("aperture.double_entry.agrees.worst_miss", value=2e-13),
            "tampered bound": change("aperture.double_entry.agrees.bound", value=1e-6),
            "tiny bound drift (2e-13 vs 1e-13)": change("aperture.double_entry.agrees.bound", value=2e-13),
            "nan value": change("aperture.history.after_10.signature", value=float("nan")),
            "missing key": drop("aperture.history.after_10.signature"),
            "extra key": lambda n: n["binding"]["k2049"].update(fake=1),
            "dropped table row": lambda n: n["curves"]["even"]["rows"].pop(),
            "swapped table rows": lambda n: n["curves"]["even"]["rows"].reverse(),
            "swapped headings": lambda n: n["curves"]["even"]["columns"].reverse(),
            "mutated table cell": lambda n: n["curves"]["even"]["rows"][5].__setitem__(1, 0.9999),
            "bool for int": change("aperture.history.exchanges", value=True),
        }
        for name, mutate in damages.items():
            new = copy.deepcopy(self.numbers)
            mutate(new)
            self.assertTrue(rp.differences(new, self.numbers), f"not noticed: {name}")

    def test_tol_metadata_compared_literally(self):
        self.assertTrue(rp.differences({"tol": 2e-12}, {"tol": 1e-12}))
        self.assertEqual(rp.differences({"tol": 1e-12}, {"tol": 1e-12}), [])

    def test_per_cell_zero_not_scaled_by_large_sibling(self):
        self.assertTrue(rp.differences([8200, 1e-9], [8200, 0]))
        self.assertTrue(rp.differences([8200, 1e-9], [8200, 0.0]))
        self.assertTrue(rp.differences([8200, 1e-11], [8200, 0.0]))
        self.assertEqual(rp.differences([8200, 0.0], [8200, 0.0]), [])
        self.assertEqual(rp.differences([8200, 1e-13], [8200, 0.0]), [])

    def test_exact_integer_literal_and_small_tol_respected(self):
        # An integer reference must never accept a float even within floating tolerance
        self.assertTrue(rp.differences(98400.00000005, 98400))
        self.assertTrue(rp.differences(1e-13, 0))
        self.assertTrue(rp.differences(0.0, 0))
        self.assertTrue(rp.differences([8200, 1e-13], [8200, 0]))
        # Requested small tol is respected without a hidden 1e-13 floor
        self.assertTrue(rp.differences(1e-14, 0.0, tol=1e-20))
        self.assertEqual(rp.differences(1e-21, 0.0, tol=1e-20), [])

    def test_tag_counting(self):
        sample = {
            "a": {"value": 1.5, "tag": "[Calculated]", "tol": 1e-12},
            "b": {"tag": "[Model input / derived bound]", "tol": 1e-12, "rows": [[1, 2.0], ["x", 4]]},
            "c": {"text": "phi(B) > theta", "tag": "[Postulate]"},
        }
        self.assertEqual(rp.count_tags(sample), {"[Calculated]": 1, "[Model input / derived bound]": 3})


if __name__ == "__main__":
    r = unittest.main(verbosity=0, exit=False).result
    print(f"{r.testsRun} reproduce tests, {len(r.failures) + len(r.errors)} failed, {len(r.skipped)} left out")
    sys.exit(0 if r.wasSuccessful() else 1)
