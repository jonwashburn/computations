"""Check the hypotheses in the published text and exercise invalid substitutions.

Run from the paper directory with python3 -I -S -B referee/verify_scope.py.
This is a manuscript regression test. It does not prove the theorems.
"""
from fractions import Fraction
from pathlib import Path
import re
import sys

if not __debug__:
    raise SystemExit("Run without optimization.")

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from encounters import I, run, bound, variation
from check_paper import compare, results

# Pair each premise with a weaker or different replacement. Require it at
# the actual statement, so that merely mentioning it elsewhere cannot pass.
cases = [
    ("domain", r"\section{The first encounter}",
     r"Take $0\le q<1$ from here on. When $q=1$, every subsequent pair is BC and A has no next partner.",
     r"Take $0\le q\le1$ from here on."),
    ("interval", r"\label{thm:interval}",
     r"Take any preparation satisfying \eqref{eq:rates} with $q<1$. Among all preparations with the same $a,b,q$",
     r"Take any preparation with the same $q$"),
    ("return", r"\label{thm:return}",
     r"Starting from a specified $H$, a finite sequence of misses of positive probability restores all immediate pair probabilities",
     r"Starting from given rates, a sequence of misses restores the miss probability"),
    ("bound", r"\label{thm:bound}",
     r"For two preparations with the same immediate probabilities and $0<q<1$",
     r"For two preparations with the same miss probability and $0<q<1$"),
    ("timing", r"\label{thm:timing}",
     r"For two preparations with equal immediate probabilities",
     r"For two preparations with equal miss probability"),
    ("two contacts", r"\label{cor:test}",
     r"Fix the immediate rates of any preparation with $q>0$. A proposed probability $S$ of meeting B first within two contacts is attainable under \eqref{eq:rates} and \eqref{eq:mix}",
     r"Fix only $q>0$. A proposed probability $S$ is attainable under \eqref{eq:rates}"),
    ("parity", r"\captionof{table}{\calc\ Every",
     r"odd count gives opposite answers at the two snapshots.",
     r"even count gives opposite answers at the two snapshots."),
    ("cycle", "A classical process can reproduce the entire stopped experiment.",
     r"Cycle through four positions with imbalances $u,v,-u,-v$.",
     "Use any four positions."),
]


def verify(source):
    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    for name, marker, words, _ in cases:
        assert source.count(marker) == 1, name
        following = source.split(marker, 1)[1].split(r"\end{", 1)[0]
        assert " ".join(words.split()) in " ".join(following.split()), name


def main():
    text = (root / "main.tex").read_text(encoding="utf8")
    compare(text, results())
    verify(text)
    for name, _, phrase, replacement in cases:
        assert text.count(phrase) == 1, name
        try:
            verify(text.replace(phrase, replacement, 1))
        except AssertionError as error:
            assert error.args == (name,), error
        else:
            raise ValueError("Undetected substitution in " + name)
    _, states = run(I)
    a, b = states[1], states[3]
    assert a.q == b.q == Fraction(1, 3)
    assert (a.a, a.b) != (b.a, b.b)
    assert (a.F, b.F) == (Fraction(1, 5), Fraction(4, 5))
    assert abs(a.F - b.F) == Fraction(3, 5) > bound(a.q) == Fraction(1, 5)
    try:
        variation(a, b)
    except ValueError as error:
        assert "matching rates" in str(error)
    else:
        raise ValueError("Unequal immediate rates were accepted.")
    print("All eight altered statements were rejected.")
    print("With only q matched the example gives a gap of 3/5, exceeding 1/5.")


if __name__ == "__main__":
    main()
