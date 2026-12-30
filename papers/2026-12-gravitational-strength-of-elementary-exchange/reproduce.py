"""Reproduce the numerical companion in a fresh directory with no cached data."""
import argparse
import csv
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
    raise SystemExit("Run without -O, -OO or PYTHONOPTIMIZE.")

ROOT = Path(__file__).resolve().parent
SOURCES = ("main.tex", "model.py", "check_paper.py", "requirements.txt",
           "reproduce.py", "tests/test_mutations.py")


def verify_sources():
    manifest = ROOT / "SHA256SUMS"
    hashes = {}
    if manifest.is_file():
        for line in manifest.read_text(encoding="utf8").splitlines():
            digest, path = line.split(maxsplit=1)
            name = Path(path.lstrip("*"))
            source = ROOT / name
            if (name.is_absolute() or ".." in name.parts or name in hashes or
                    source.is_symlink() or ROOT not in source.resolve().parents):
                raise ValueError(f"Invalid checksum path {name}")
            if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Checksum mismatch for {name}")
            hashes[name] = digest
        if any(Path(name) not in hashes for name in SOURCES):
            raise ValueError("Incomplete checksum manifest")
    for name in SOURCES:
        if not (ROOT / name).is_file():
            raise ValueError(f"Missing source {name}")


def fresh(out):
    out = out.expanduser().resolve()
    repo = next((p for p in (ROOT, *ROOT.parents) if (p / ".git").exists()), ROOT)
    if repo == out or repo in out.parents or out.exists():
        raise ValueError("Specify an unused directory outside the repository")
    verify_sources()
    out.mkdir(parents=True, exist_ok=False)
    (out / "tests").mkdir()
    for name in SOURCES:
        shutil.copyfile(ROOT / name, out / name)
    env = os.environ.copy()
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                "NUMEXPR_NUM_THREADS", "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        env[key] = "1"
    env.update(PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1", MPMATH_NOGMPY="1")
    env.pop("PYTHONPATH", None)
    subprocess.run([sys.executable, "-B", "reproduce.py", "--compute"],
                   cwd=out, env=env, check=True)


def calculate():
    from check_paper import check_text, expected_rows
    from model import C, ME, H, G_REF, G_SD, MU_E, TAU_E, PRESSURES, DENSITY, ATOM_MASS
    from model import compute, mp

    result = compute()
    check_text((ROOT / "main.tex").read_text(encoding="utf8"), result)
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    if suite.countTestCases() == 0 or not unittest.TextTestRunner().run(suite).wasSuccessful():
        raise SystemExit("Mutation tests failed")
    with (ROOT / "table.csv").open("x", newline="", encoding="utf8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["provenance", "terms", "phase_1e-23", "step_m_1e-35", "G_SI_1e-11"])
        for row in expected_rows(result["rows"]):
            writer.writerow(["[Calculated]", *row])
    with (ROOT / "figure.csv").open("x", newline="", encoding="utf8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["provenance", "direction", "left", "center", "right", "extrapolated"])
        for label, row in zip(("forward", "backward"), result["geometry"]):
            writer.writerow(["[Calculated]", label, *(f"{x/100:.2f}" for x in row)])
    with (ROOT / "results.txt").open("x", encoding="utf8") as f:
        def emit(tag, title, data):
            values = " ".join(f"{k}={mp.nstr(v, 22)}" for k, v in data.items())
            print(f"[{tag}] {title} {values}", file=f)

        print("[Assumed] One binary channel per area a^2, optical matching and the electron phase model.", file=f)
        emit("Model input / derived bound", "NIST CODATA 2022, SI",
             dict(c=C, h=H, electron_mass=ME, muon_ratio=MU_E, tau_ratio=TAU_E,
                  G_reference=G_REF, G_uncertainty=G_SD))
        emit("Model input / derived bound", "Gravity from Exchange v0.2, Table 2, SI",
             dict(atom_mass=ATOM_MASS, number_density=DENSITY,
                  pressure_table=PRESSURES[0], pressure_direct=PRESSURES[1]))
        for row in result["rows"]:
            emit("Calculated", "Optical series, SI", row)
        for key in ("comparison", "mixture", "gap"):
            emit("Calculated", key, result[key])
        for label, data in zip(("table", "direct"), result["gases"]):
            emit("Estimated", f"Gas, {label} pressure, SI", data)
    print("[Calculated] Wrote table.csv, figure.csv and results.txt in", ROOT)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--from-scratch", type=Path, metavar="NEW_DIRECTORY")
    group.add_argument("--compute", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.compute:
        calculate()
    else:
        fresh(args.from_scratch)
