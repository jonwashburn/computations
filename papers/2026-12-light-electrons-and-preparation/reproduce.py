#!/usr/bin/env python3
"""Hermetic from-scratch reproduction runner for:
'Light Modes, Identical Electrons, and Finite Preparation in Charged Exchange Dynamics'.

Usage:
    python3 reproduce.py --from-scratch <new-output-dir>
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

if not __debug__ or sys.flags.optimize:
    raise SystemExit("Refusing optimized Python run (-O / PYTHONOPTIMIZE).")
if os.environ.get("PYTHONOPTIMIZE", "").strip() not in ("", "0"):
    raise SystemExit("Refusing PYTHONOPTIMIZE environment variable; assertions must stay active.")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[1] != "--from-scratch":
        raise SystemExit("Usage: python3 reproduce.py --from-scratch <new-output-dir>")

    pkg_dir = Path(__file__).resolve().parent
    out_dir = Path(sys.argv[2]).resolve()

    if out_dir == pkg_dir or pkg_dir in out_dir.parents:
        raise SystemExit(f"Output directory must lie outside the source package: {out_dir}")
    if out_dir.exists() and any(out_dir.iterdir()):
        raise SystemExit(f"Refusing non-empty output directory under --from-scratch: {out_dir}")

    pkg_fx = pkg_dir / "model/fixtures.json"
    if not pkg_fx.is_file():
        raise SystemExit(f"Missing packaged reference fixture required for byte-for-byte check: {pkg_fx}")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "model").mkdir(parents=True, exist_ok=True)
    (out_dir / "tests").mkdir(parents=True, exist_ok=True)

    # Copy ONLY source code and manuscript (never precomputed fixtures or caches)
    sources = [
        ("model/engine.py", "model/engine.py"),
        ("check_paper.py", "check_paper.py"),
        ("tests/test_adversarial.py", "tests/test_adversarial.py"),
        ("reproduce.py", "reproduce.py"),
        ("main.tex", "main.tex"),
    ]
    for rel_src, rel_dst in sources:
        src = pkg_dir / rel_src
        if not src.is_file():
            raise SystemExit(f"Missing required source file: {src}")
        shutil.copy2(src, out_dir / rel_dst)

    env = dict(os.environ)
    env["PYTHONHASHSEED"] = "0"
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["OMP_NUM_THREADS"] = "1"
    env["OPENBLAS_NUM_THREADS"] = "1"
    env["MKL_NUM_THREADS"] = "1"
    env.pop("PYTHONOPTIMIZE", None)

    print("[1/3] Running model/engine.py from scratch...", flush=True)
    p1 = subprocess.run(
        [sys.executable, "-B", str(out_dir / "model/engine.py"), str(out_dir / "model")],
        cwd=out_dir, env=env, check=True, capture_output=True, text=True,
    )
    print(p1.stdout, end="", flush=True)

    print("[2/3] Running check_paper.py against main.tex...", flush=True)
    p2 = subprocess.run(
        [sys.executable, "-B", str(out_dir / "check_paper.py"), str(out_dir / "main.tex"), str(out_dir / "model/fixtures.json")],
        cwd=out_dir, env=env, check=True, capture_output=True, text=True,
    )
    print(p2.stdout, end="", flush=True)

    print("[3/3] Running adversarial mutation suite tests/test_adversarial.py...", flush=True)
    p3 = subprocess.run(
        [sys.executable, "-B", str(out_dir / "tests/test_adversarial.py"), str(out_dir)],
        cwd=out_dir, env=env, check=True, capture_output=True, text=True,
    )
    print(p3.stdout, end="", flush=True)

    out_fx = out_dir / "model/fixtures.json"
    out_sha = sha256_file(out_fx)
    pkg_sha = sha256_file(pkg_fx)
    if pkg_sha != out_sha:
        raise SystemExit(f"Determinism mismatch: regenerated {out_sha} != packaged {pkg_sha}")

    summary = {
        "status": "PASS",
        "from_scratch": True,
        "output_dir": str(out_dir),
        "environment": {
            "python_version": sys.version.split()[0],
            "platform": platform.platform(),
            "machine": platform.machine(),
        },
        "source_sha256": {
            rel_dst: sha256_file(out_dir / rel_dst) for _, rel_dst in sources
        },
        "fixtures_sha256": out_sha,
        "packaged_fixtures_sha256": pkg_sha,
        "exact_byte_match_with_packaged": True,
        "tests_txt_sha256": sha256_file(out_dir / "model/TESTS.txt"),
        "check_paper_output": p2.stdout.strip(),
        "adversarial_summary": p3.stdout.strip().splitlines()[-1] if p3.stdout.strip() else "",
    }
    (out_dir / "REPRODUCE_RECEIPT.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
