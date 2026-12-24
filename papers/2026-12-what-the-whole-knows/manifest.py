"""Produce or verify the inventory of source bytes. The inventory excludes itself."""
from hashlib import sha256
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
SEAL = "SHA256SUMS"
PAPER = "main.tex"
INPUTS = (
    PAPER, "check_paper.py", "compare.py", "manifest.py", "model.js", "observe.js",
    "reference.py", "regenerate.py", "reproduce.py", "semantics.py", "tests/test_defects.py",
)
DOCUMENTS = ("README.md", "LICENSE", "requirements.txt")


def inventory(root=HERE):
    names = set(INPUTS + DOCUMENTS)
    for item in root.rglob("*"):
        rel = item.relative_to(root)
        if item.is_symlink():
            raise ValueError(f"unexpected symbolic link {rel}")
        if "__pycache__" in rel.parts or item.name == ".DS_Store":
            continue
        if item.is_dir() or str(rel) == SEAL or str(rel) in names:
            continue
        if (rel.parts[0] in {"referee","fonts","brand"} or str(rel) == "recognitionphysics-paper.sty") and re.fullmatch(r"[A-Za-z0-9_. /-]+", str(rel)):
            names.add(str(rel))
        else:
            raise ValueError(f"unexpected source {rel}")
    found = {}
    for name in sorted(names):
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"missing or invalid source {name}")
        found[name] = sha256(path.read_bytes()).hexdigest()
    return found


def lines(found):
    return "".join(f"{digest}  {name}\n" for name, digest in found.items())


def verified():
    found = inventory()
    if (HERE / SEAL).is_symlink() or (HERE / SEAL).read_text("utf-8") != lines(found):
        raise ValueError("source inventory differs from SHA256SUMS")
    return found


if __name__ == "__main__":
    if sys.argv[1:] == ["--list"]:
        print(lines(inventory()), end="")
    elif len(sys.argv) == 1:
        print("[Calculated]", len(verified()), "source files match SHA256SUMS")
    else:
        raise SystemExit("usage: python3 manifest.py [--list]")
