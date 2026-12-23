# Passive physical memory, operational meaning and invariant mass in finite complex-exchange webs

Jonathan Washburn · Recognition Physics Research Institute, Austin, TX · 23 December 2026

Which partner did a system meet first? In one finite web a listener can recover the answer after any finite interruption. A nearly identical preparation has the same energy and momentum and leaves no trace the listener can use. The paper identifies what makes recovery possible and what changes when encounter probabilities vary continuously.

[Read the preprint](paper/public/main.pdf) · [Public source](paper/public/main.tex) · [Calculation guide](verification/README.md) · [Five referee reports and responses](referee/README.md)

## Reproduce the calculations

Use CPython 3.10.12 in a standalone copy of this folder. Choose a new output directory outside the repository with an existing parent. The calculation needs only the standard library and runs offline.

```sh
sha256sum -c SHA256SUMS
python3 -I -B verification/reproduce.py --from-scratch ../new-results
python3 -I -B verification/check_paper.py paper/main.tex
python3 -I -B paper/restore.py paper/main.tex paper/public/main.tex
```

On macOS use `shasum -a 256 -c SHA256SUMS`. The run regenerates the article source, figures, tables and data, compares them byte for byte and runs 15 tests. The last command verifies the public attribution separately. The [MIT license](verification/LICENSE) covers the companion software. The paper is available under CC BY 4.0.

The calculations test finite examples. The mass relation assumes the encoding and costs in the paper. The pilot is a proposed experiment. A zero in the interference pattern supplies no mechanism for reversing a flow.

## What the referees read

The [five original reports](referee/reports.zip) cover three anonymous versions. The final reading, round03, examined the enclosed `proof06` source and calculation package. The [anonymous PDF](paper/main.pdf) has SHA-256 `850244f448e6771dadf2b5b94f9a784d038ab14c8d591b11b048c1725ed1defd`. Public attribution adds the author, affiliation and date on page 1 and the PDF author field. The scientific text and pagination are identical. The [review notes](referee/README.md) map each report to its source and explain how to verify the original files.
