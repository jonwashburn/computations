"""Apply only the three public attribution fields to the reviewed source."""
from pathlib import Path
import hashlib, sys
AUTHOR = "Jonathan Washburn"
AFFILIATION = "Recognition Physics Research Institute, Austin, TX"
DATE = "23 December 2026"
REVIEWED = "b1164a66a43f1ae15bf8b3dbefe7fa51b59de73248436ba201464e977ba53df8"
MARK = r"\vspace{7pt}\noindent"
LINE = (r"\rlap{\raisebox{5pt}[0pt][0pt]{\makebox[\linewidth]{\sffamily\small\color{ink}"
        r"\textbf{" + AUTHOR + r"}\enspace\textperiodcentered\enspace " + AFFILIATION +
        r"\hfill " + DATE + r"}}}")
def attributed(data):
    if hashlib.sha256(data).hexdigest() != REVIEWED:
        raise ValueError("Expected the reviewed anonymous source")
    s = data.decode("utf-8")
    if s.count(MARK)!=1 or s.count("pdfauthor={}")!=1:
        raise ValueError("Expected exactly one byline location and empty Author")
    return s.replace("pdfauthor={}","pdfauthor={"+AUTHOR+"}").replace(MARK,MARK+LINE).encode()
if __name__ == "__main__":
    orig = Path(sys.argv[1]).read_bytes()
    out = Path(sys.argv[2])
    public = attributed(orig)
    if out.exists():
        if out.read_bytes() != public:
            raise ValueError("The attributed source differs")
        print("Attribution verified. All other source bytes identical.")
    else:
        with out.open("xb") as f:
            f.write(public)
    print(hashlib.sha256(public).hexdigest(),out)
