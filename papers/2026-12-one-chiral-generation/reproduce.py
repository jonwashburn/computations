#!/usr/bin/env python3
"""Hermetic from-scratch reproduction and end-to-end verification script for:
'One Chiral Generation and the Mass Wall: Anomaly Cancellation and Mass Freedom
in Five-Switch Exchange Slots' (Jonathan Washburn, 2026).

Usage:
    python3 reproduce.py --from-scratch /tmp/one_chiral_generation_out
    python3 reproduce.py --from-scratch /tmp/one_chiral_generation_out --paper paper/main.tex
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List


def _enforce_runtime_guards() -> None:
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise SystemExit(
            "ERROR: Refusing to run under -O or PYTHONOPTIMIZE. "
            "Runtime assertions must remain active."
        )


def _deterministic_env() -> Dict[str, str]:
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env["PYTHONHASHSEED"] = "0"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env["NUMEXPR_NUM_THREADS"] = "1"
    env["MPLBACKEND"] = "Agg"
    return env


def _write_csv(path: Path, fieldnames: List[str], rows: List[Dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in fieldnames})


def _compare_fixture_values(fresh: Any, shipped: Any, path: str = "root") -> None:
    """Recursively compare freshly computed fixtures against shipped fixtures.json."""
    if isinstance(fresh, float) and isinstance(shipped, float):
        if abs(fresh - shipped) > 1e-9:
            raise AssertionError(f"Fixture float drift at {path}: fresh={fresh} vs shipped={shipped}")
        return
    if type(fresh) is not type(shipped):
        raise AssertionError(f"Fixture type mismatch at {path}: {type(fresh)} vs {type(shipped)}")
    if isinstance(fresh, dict):
        if set(fresh.keys()) != set(shipped.keys()):
            raise AssertionError(f"Fixture keys mismatch at {path}: {set(fresh.keys())} vs {set(shipped.keys())}")
        for k in fresh:
            _compare_fixture_values(fresh[k], shipped[k], f"{path}.{k}")
        return
    if isinstance(fresh, list):
        if len(fresh) != len(shipped):
            raise AssertionError(f"Fixture list length mismatch at {path}: {len(fresh)} vs {len(shipped)}")
        for i, (a, b) in enumerate(zip(fresh, shipped)):
            _compare_fixture_values(a, b, f"{path}[{i}]")
        return
    if fresh != shipped:
        raise AssertionError(f"Fixture value mismatch at {path}: fresh={fresh!r} vs shipped={shipped!r}")


def run_local_generation(work_dir: Path, font_dir: Path | None, reference_fixtures: Path | None) -> Path:
    """Execute full deterministic computation inside work_dir from scratch."""
    sys.path.insert(0, str(work_dir))
    from model.engine import (  # noqa: E402
        build_fixtures,
        build_full_verification_bundle,
        run_self_tests,
    )
    from generate_figures import generate_all_figures  # noqa: E402

    out_dir = work_dir / "outputs"
    if out_dir.exists():
        raise SystemExit(
            f"ERROR: Cached outputs directory already exists at {out_dir}. "
            "Refusing cached intermediates under --from-scratch."
        )
    out_dir.mkdir(parents=True, exist_ok=False)

    bundle = build_full_verification_bundle()
    fixtures = build_fixtures(bundle)
    tests_txt = run_self_tests(bundle, fixtures)

    fixtures_payload = {
        "provenance": "[Calculated], [Model input / derived bound], and [Estimated]",
        "count": len(fixtures),
        "fixtures": fixtures,
    }

    # If shipped reference fixtures exist, verify fresh calculation matches every single fixture!
    fixture_cmp_note = ""
    if reference_fixtures is not None and reference_fixtures.is_file():
        shipped_payload = json.loads(reference_fixtures.read_text(encoding="utf-8"))
        _compare_fixture_values(fixtures_payload, shipped_payload)
        fixture_cmp_note = (
            f"FIXTURE CROSS-CHECK: {len(fixtures)}/{len(fixtures)} freshly calculated fixtures "
            "match shipped model/fixtures.json exactly.\n"
        )

    for dest in (work_dir / "model" / "fixtures.json", out_dir / "fixtures.json"):
        dest.write_text(json.dumps(fixtures_payload, indent=2) + "\n", encoding="utf-8")

    (out_dir / "summary.json").write_text(
        json.dumps(bundle, indent=2) + "\n", encoding="utf-8"
    )

    # CSV filenames aligned directly with current manuscript table numbering (Tables 2..5)
    _write_csv(
        out_dir / "table2_even_slots.csv",
        [
            "provenance",
            "index",
            "bits",
            "n_c",
            "n_w",
            "color_rep",
            "weak_rep",
            "multiplet",
            "T3",
            "6Y",
            "Y",
            "Q",
            "B_minus_L",
            "(6Y)^3",
            "su3_cubic_coeff",
        ],
        [{"provenance": "[Calculated]", **row} for row in bundle["even_slots"]["rows"]],
    )

    _write_csv(
        out_dir / "table3_weight_ratio_sweep.csv",
        [
            "provenance",
            "lambda_c_over_lambda_w",
            "lambda_c",
            "lambda_w",
            "gravitational_Y",
            "cubic_Y3",
            "mixed_color_Y",
            "mixed_weak_Y",
            "cubic_SU3",
            "all_five_zero",
        ],
        [
            {"provenance": "[Calculated]", **row}
            for row in bundle["weight_ratio_uniqueness"]["count_linear_sweep"]
        ],
    )

    _write_csv(
        out_dir / "table4_gaussian_spectrum.csv",
        [
            "provenance",
            "frob_sq",
            "price",
            "unit_det_count",
            "sl2_count",
            "sl2_Z_count",
            "x_max_sq_singular",
            "sigma_max",
        ],
        [
            {"provenance": "[Calculated]", **row}
            for row in bundle["gaussian_shear"]["spectrum"]
        ],
    )

    lepton_rows = []
    for key in ("m_tau_over_m_mu", "m_mu_over_m_e", "m_tau_over_m_e", "m_tau_over_m_mu_pdg2022"):
        r = bundle["lepton_ladder_falsification"]["ratios"][key]
        lepton_rows.append({"provenance": "[Model input / derived bound]", **r})
    _write_csv(
        out_dir / "table5_lepton_falsification.csv",
        [
            "provenance",
            "name",
            "measured",
            "uncertainty",
            "log_phi",
            "n_low",
            "phi_low",
            "n_high",
            "phi_high",
            "nearest_n",
            "nearest_phi",
            "signed_gap_vs_rung_pct",
            "signed_gap_vs_measured_pct",
            "sigma_deviation",
        ],
        lepton_rows,
    )

    fig_dir = out_dir / "figures"
    fig_paths = generate_all_figures(fig_dir, font_dir)
    for fp in fig_paths:
        assert fp.is_file() and fp.stat().st_size > 1000

    combined_log = tests_txt + fixture_cmp_note
    for dest in (work_dir / "model" / "TESTS.txt", out_dir / "TESTS.txt"):
        dest.write_text(combined_log, encoding="utf-8")

    print(combined_log)
    print(f"[Calculated] Regenerated all tables, {len(fixtures)} fixtures, and {len(fig_paths)} vector figures in {out_dir}")
    return out_dir


def run_from_scratch(
    target_dir: Path,
    source_root: Path,
    paper_path: Path | None,
    skip_fixture_compare: bool = False,
) -> None:
    """Copy ONLY clean source scripts and main.tex into a brand-new directory,
    recompute everything from scratch, compare against shipped fixtures.json,
    and run BOTH check_paper.py and tests/test_adversarial.py.
    """
    target_dir = target_dir.resolve()
    if target_dir.exists():
        raise SystemExit(
            f"ERROR: Target directory {target_dir} already exists. "
            "Pass a brand-new directory path to --from-scratch."
        )
    try:
        target_dir.relative_to(source_root.resolve())
        raise SystemExit(
            "ERROR: --from-scratch target must lie outside the source companion directory."
        )
    except ValueError:
        pass

    if paper_path is None:
        for cand in (source_root / "paper" / "main.tex", source_root.parent / "paper" / "main.tex"):
            if cand.is_file():
                paper_path = cand
                break
    if paper_path is None or not paper_path.is_file():
        raise SystemExit(
            "ERROR: Manuscript main.tex not found (checked companion/paper/main.tex and ../paper/main.tex). "
            "Pass --paper <path-to-main.tex>."
        )

    target_dir.mkdir(parents=True, exist_ok=False)
    (target_dir / "model").mkdir(parents=True, exist_ok=False)
    (target_dir / "tests").mkdir(parents=True, exist_ok=False)
    (target_dir / "paper").mkdir(parents=True, exist_ok=False)

    for rel in (
        "LICENSE",
        "requirements.txt",
        "reproduce.py",
        "generate_figures.py",
        "check_paper.py",
        "model/__init__.py",
        "model/engine.py",
        "tests/test_adversarial.py",
    ):
        src = source_root / rel
        if not src.is_file():
            raise SystemExit(f"ERROR: Required source file missing: {src}")
        shutil.copy2(src, target_dir / rel)

    copied_paper = target_dir / "paper" / paper_path.name
    shutil.copy2(paper_path, copied_paper)

    # Copy shipped fixtures.json as read-only comparison baseline (never read as input to model!)
    # Fail loudly if missing unless --bootstrap-fixtures is explicitly requested!
    ref_fixtures_dst: Path | None = None
    shipped_fixtures = source_root / "model" / "fixtures.json"
    if not skip_fixture_compare:
        if not shipped_fixtures.is_file():
            raise SystemExit(
                f"ERROR: Shipped reference fixtures missing at {shipped_fixtures}. "
                "Cannot perform fixture cross-check (pass --bootstrap-fixtures only when generating a new version)."
            )
        ref_fixtures_dst = target_dir / "_shipped_reference_fixtures.json"
        shutil.copy2(shipped_fixtures, ref_fixtures_dst)

    font_src = source_root.parent / "paper" / "fonts"
    copied_fonts: Path | None = None
    if font_src.is_dir():
        copied_fonts = target_dir / "fonts"
        shutil.copytree(font_src, copied_fonts)

    env = _deterministic_env()
    cmd = [sys.executable, str(target_dir / "reproduce.py"), "--_internal-run"]
    if copied_fonts is not None:
        cmd.extend(["--font-dir", str(copied_fonts)])
    if ref_fixtures_dst is not None:
        cmd.extend(["--reference-fixtures", str(ref_fixtures_dst)])
    res = subprocess.run(cmd, cwd=str(target_dir), env=env, check=False)
    if res.returncode != 0:
        raise SystemExit(res.returncode)

    # Run manuscript verifier (check_paper.py) with relative paths so TESTS.txt embeds no /tmp path
    chk = subprocess.run(
        [
            sys.executable,
            "check_paper.py",
            "--paper",
            f"paper/{paper_path.name}",
            "--outputs",
            "outputs",
        ],
        cwd=str(target_dir),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    print(chk.stdout, end="")
    if chk.stderr:
        print(chk.stderr, file=sys.stderr, end="")
    if chk.returncode != 0:
        raise SystemExit(chk.returncode)

    # Run adversarial test suite (tests/test_adversarial.py)
    adv = subprocess.run(
        [sys.executable, str(target_dir / "tests" / "test_adversarial.py")],
        cwd=str(target_dir),
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    print(adv.stdout, end="")
    if adv.stderr:
        print(adv.stderr, file=sys.stderr, end="")
    if adv.returncode != 0:
        raise SystemExit(adv.returncode)

    # Append check_paper.py and adversarial summaries cleanly to model/TESTS.txt and outputs/TESTS.txt
    extra_receipt = "\n# Automated Manuscript Verification (check_paper.py)\n" + chk.stdout.strip() + "\n\n# Adversarial Suite (tests/test_adversarial.py)\n" + adv.stdout.strip() + "\n"
    for dest in (target_dir / "model" / "TESTS.txt", target_dir / "outputs" / "TESTS.txt"):
        prev = dest.read_text(encoding="utf-8")
        dest.write_text(prev + extra_receipt, encoding="utf-8")

    # Remove temporary reference comparison copy so scratch dir contains only clean artifacts
    if ref_fixtures_dst is not None and ref_fixtures_dst.exists():
        ref_fixtures_dst.unlink()

    if skip_fixture_compare:
        print(f"FROM-SCRATCH BOOTSTRAP, MANUSCRIPT CHECK, AND ADVERSARIAL SUITE SUCCEEDED (FIXTURE CROSS-CHECK SKIPPED): {target_dir}")
    else:
        print(f"FROM-SCRATCH REPRODUCTION, FIXTURE CHECK, MANUSCRIPT CHECK, AND ADVERSARIAL SUITE SUCCEEDED: {target_dir}")


def main() -> None:
    _enforce_runtime_guards()
    parser = argparse.ArgumentParser(description="Hermetic reproduction for One Chiral Generation and the Mass Wall.")
    parser.add_argument(
        "--from-scratch",
        type=Path,
        default=None,
        help="Brand-new directory outside the repo in which to reproduce and verify all outputs from source only.",
    )
    parser.add_argument(
        "--paper",
        type=Path,
        default=None,
        help="Path to main.tex (defaults to companion/paper/main.tex or ../paper/main.tex).",
    )
    parser.add_argument(
        "--bootstrap-fixtures",
        action="store_true",
        help="Skip comparison against an older shipped fixtures.json when regenerating fixtures for a new version.",
    )
    parser.add_argument("--_internal-run", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--font-dir", type=Path, default=None, help=argparse.SUPPRESS)
    parser.add_argument("--reference-fixtures", type=Path, default=None, help=argparse.SUPPRESS)
    args = parser.parse_args()

    source_root = Path(__file__).resolve().parent
    if args._internal_run:
        run_local_generation(source_root, args.font_dir, args.reference_fixtures)
        return

    if args.from_scratch is None:
        raise SystemExit(
            "ERROR: Pass --from-scratch <new-out-dir> for hermetic reproduction "
            "(refusing in-place execution over cached intermediates)."
        )

    run_from_scratch(args.from_scratch, source_root, args.paper, skip_fixture_compare=args.bootstrap_fixtures)


if __name__ == "__main__":
    main()
