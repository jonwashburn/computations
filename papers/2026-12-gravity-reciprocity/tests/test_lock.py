"""Adversarial mutation tests verifying check_paper.py and math assertions reject defects."""
import shutil
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

import check_paper

ROOT = Path(__file__).resolve().parent.parent


class LockstepMutationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tables = check_paper.calculate_all()

    def _mutated_papers_dir(self, paper_name: str, old: str, new: str) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="mut-papers-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        shutil.copytree(ROOT / "papers", tmp / "papers")
        target = tmp / "papers" / paper_name / "main.tex"
        txt = target.read_text(encoding="utf-8")
        self.assertIn(old, txt)
        target.write_text(txt.replace(old, new, 1), encoding="utf-8")
        return tmp / "papers"

    def test_baseline_passes(self) -> None:
        count = check_paper.check_tex_lockstep(ROOT / "papers", self.tables)
        self.assertGreaterEqual(count, 60)

    def test_paper1_sign_flip_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "TwoPressureTestsForGravity",
            r"L=\frac{100}{81}P-\frac{25}{16}D",
            r"L=\frac{100}{81}P+\frac{25}{16}D",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper1_table_row_swap_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "TwoPressureTestsForGravity",
            r"Three fast groups and twenty at rest & 32 & 40 & $32/5$ & $32/5$\\",
            r"Three fast groups and twenty at rest & 32 & 40 & $36/5$ & $36/5$\\",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper2_mode_rank_mutation_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "NineLightDirections",
            r"Number of independent modes & 0 & 2 & 3 & 6\\",
            r"Number of independent modes & 0 & 1 & 3 & 6\\",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper3_table1_entry_flip_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "TenLightTrialsForGravity",
            r"1&1&$-1$&$-4$&$-2$&3&2&$xz$\\",
            r"1&1&$-1$&$-4$&2&3&2&$xz$\\",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper4_gram_sign_mutation_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "FiveExchangeResponsesForGravity",
            r"\Ein=A+C+D-I-2W=-\det G",
            r"\Ein=A+C+D-I+2W=-\det G",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper5_inequality_flip_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "SignOfGravityFromCyclicWork",
            r"z\le k/4+\delta",
            r"z\ge k/4+\delta",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_paper6_probe_coefficient_mutation_rejected(self) -> None:
        mut = self._mutated_papers_dir(
            "WaveAfterTheSourceStops",
            r"g(x)=2\e^x-15\e^{2x}+30\e^{3x}-17\e^{4x}",
            r"g(x)=2\e^x-15\e^{2x}+30\e^{3x}-16\e^{4x}",
        )
        with self.assertRaises(AssertionError):
            check_paper.check_tex_lockstep(mut, self.tables)

    def test_csv_tampering_rejected(self) -> None:
        tmp = Path(tempfile.mkdtemp(prefix="mut-csv-"))
        self.addCleanup(shutil.rmtree, tmp, True)
        for key, rows in self.tables.items():
            (tmp / f"{key}.csv").write_bytes(check_paper.csv_bytes(rows))
        self.assertEqual(check_paper.check_csv_dir(tmp, self.tables), 21)
        # Tamper one byte in one CSV
        p = tmp / "paper6_leading_example.csv"
        p.write_bytes(p.read_bytes().replace(b"1/20", b"1/21", 1))
        with self.assertRaises(AssertionError):
            check_paper.check_csv_dir(tmp, self.tables)

    def test_nine_directions_rank_drops_if_ninth_removed(self) -> None:
        # Removing the 9th covector (3, -2, -2, 1) must leave a 2-dimensional nullspace in Sym^2(R^4)
        covs = [
            (1, 0, 0, -1), (1, 0, 0, 1),
            (1, -1, 0, 0), (1, 1, 0, 0),
            (1, 0, -1, 0), (1, 0, 1, 0),
            (5, -4, 0, 3), (5, 0, -4, 3),
        ]
        # Build 8x10 matrix for symmetric 4x4 Q
        pairs = [(i, j) for i in range(4) for j in range(i, 4)]
        rows = []
        for k in covs:
            rows.append([Fraction(k[i] * k[j] * (1 if i == j else 2)) for i, j in pairs])
        # Gaussian elimination rank
        mat = [r[:] for r in rows]
        rank = 0
        for col in range(10):
            piv = next((r for r in range(rank, len(mat)) if mat[r][col] != 0), None)
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            scale = mat[rank][col]
            mat[rank] = [v / scale for v in mat[rank]]
            for r in range(len(mat)):
                if r != rank and mat[r][col] != 0:
                    f = mat[r][col]
                    mat[r] = [mat[r][c] - f * mat[rank][c] for c in range(10)]
            rank += 1
        self.assertEqual(rank, 8)  # 10 - 8 = 2D nullspace -> non-unique cone!


if __name__ == "__main__":
    unittest.main()
