"""Make a fresh working copy from checked inputs, then populate results once."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
import sys

from manifest import HERE, INPUTS, verified


def reproduce(destination):
    if not __debug__ or sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE"):
        raise ValueError("disable Python optimization and unset PYTHONOPTIMIZE")
    if sys.version_info < (3, 10):
        raise ValueError("Python 3.10 or later required")
    destination = destination.expanduser().resolve()
    if destination.is_relative_to(HERE):
        raise ValueError("choose a new directory outside the source package")
    if any((p / ".git").exists() for p in destination.parents):
        raise ValueError("choose a new directory outside version control")
    digests = verified()
    destination.mkdir(mode=0o700, parents=True, exist_ok=False)
    source = destination / "verification"
    source.mkdir()
    for name in INPUTS:
        data = (HERE / name).read_bytes()
        if sha256(data).hexdigest() != digests[name]:
            raise ValueError(f"input changed during copy {name}")
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as file:
            file.write(data)
    env = dict(PATH=os.environ["PATH"], LC_ALL="C", TZ="UTC", OMP_NUM_THREADS="1",
               OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1",
               NUMEXPR_NUM_THREADS="1", PYTHONHASHSEED="0", PYTHONNOUSERSITE="1")
    # No packages, cached output, user site, startup hooks, data fetches or RNG.
    subprocess.run([sys.executable, "-B", "-s", "-S", "regenerate.py"],
                   cwd=source, env=env, check=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--from-scratch", metavar="NEWDIR", type=Path, required=True)
    try:
        reproduce(p.parse_args().from_scratch)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Reproduction stopped. {exc}")
