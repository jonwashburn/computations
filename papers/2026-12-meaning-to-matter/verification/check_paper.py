"""Recompute the inserts, require the reviewed symbolic text and compare bytes."""
import sys
sys.dont_write_bytecode = True
import hashlib
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from model import CAL, require
from render import outputs

TEMPLATE = "5188aba92f569984ff9de0a6f86844cc1f568e4b0c6515870809618b715a31cd"


def compare(path, expected):
    actual = path.read_bytes()
    if actual != expected:
        at = next((i for i, (x,y) in enumerate(zip(actual,expected)) if x != y),
                  min(len(actual),len(expected)))
        line = actual[:at].count(b"\n")+1
        raise ValueError(f"{path.name} differs at byte {at}, line {line}")


def regenerated():
    require(hashlib.sha256((HERE/"article.tex.in").read_bytes()).hexdigest() == TEMPLATE,
            "symbolic template drift")
    return {k:v.encode("utf8") for k,v in outputs().items()}


def check(root, article=None):
    for name, data in regenerated().items():
        path = article if article is not None and name == "paper/main.tex" else root/name
        compare(path, data)


if __name__ == "__main__":
    require(not sys.flags.optimize and "PYTHONOPTIMIZE" not in os.environ,
            "disable optimization")
    require(len(sys.argv) <= 2, "usage: check_paper.py [main.tex]")
    check(HERE.parent, Path(sys.argv[1]) if len(sys.argv) == 2 else None)
    print(CAL, "PASS. Source, numerical inserts, tables, figures, CSV and JSON agree.")
