"""Scan a distribution using one UTF-8 regular expression per policy line."""
from pathlib import Path
import re
import subprocess
import sys
import unicodedata


def inspect(path):
    if path.suffix.lower() == ".pdf":
        for argv in (["pdftotext", "-layout", str(path), "-"],
                     ["pdfinfo", str(path)], ["pdfinfo", "-url", str(path)],
                     ["pdfinfo", "-meta", str(path)]):
            yield subprocess.run(argv, check=True, capture_output=True).stdout.decode("utf8")
    else:
        yield path.read_bytes().decode("utf8")


def scan(root, policy):
    rules = [re.compile(x, re.I) for x in policy.read_text(encoding="utf8").splitlines()
             if x.strip() and not x.startswith("#")]
    if not rules or not root.is_dir() or root.is_symlink():
        raise ValueError("empty policy or invalid root")
    errors, n = [], 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("linked file")
        name = path.relative_to(root).as_posix()
        chunks = [name]
        if not path.is_dir():
            if not path.is_file():
                raise ValueError("nonregular file")
            n += 1
            chunks.extend(inspect(path))
        for text in chunks:
            text = unicodedata.normalize("NFKC", text).replace("\u00ad","")
            flat = re.sub(r"-\s*\n\s*","",text)
            for i, pat in enumerate(rules, 1):
                if pat.search(text) or pat.search(flat):
                    errors.append((name,i))
    if errors or not n:
        raise ValueError(f"scan failed, files {n}, matches by name and rule {errors}")
    print("[Calculated] PASS.", n, "files inspected with",len(rules),"supplied rules.")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_redlines.py DISTRIBUTION POLICY_FILE")
    scan(Path(sys.argv[1]),Path(sys.argv[2]))
