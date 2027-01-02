import subprocess
import sys
from pathlib import Path
import unittest

from check_paper import TEX, verify


class Article(unittest.TestCase):
    def setUp(self):
        self.text = TEX.read_text()

    def test_exact(self):
        verify(self.text)

    def wrong(self, good, bad):
        self.assertIn(good, self.text)
        with self.assertRaises(AssertionError):
            verify(self.text.replace(good, bad, 1), pin=False)

    def test_sign_and_ratio(self):
        self.wrong("g(z-y)", "g(z+y)")
        self.wrong("1&0\\\\-1&1", "1&0\\\\1&1")
        self.wrong("$(21/20)^4<3/2$", "$(21/20)^4>3/2$")

    def test_precision(self):
        self.wrong("$9/25$", "$0.36$")

    def test_swapped_rows(self):
        rows = self.text.split(r"\midrule")[1].split(r"\bottomrule")[0].strip().splitlines()
        self.wrong("\n".join(rows), "\n".join(reversed(rows)))

    def test_direction(self):
        self.wrong(r"\E K_q\ge", r"\E K_q\le")
        self.wrong(r"K_q\le m)\le\frac", r"K_q\le m)\ge\frac")

    def test_optimized(self):
        for program in ("check_paper.py", "reproduce.py"):
            p = subprocess.run([sys.executable, "-B", "-O", str(Path(program))],
                               capture_output=True)
            self.assertNotEqual(p.returncode, 0)
            self.assertTrue(b"assertions enabled" in p.stderr or b"unsupported" in p.stderr)
