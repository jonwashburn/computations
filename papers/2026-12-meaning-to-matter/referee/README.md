# Referee reports

[Download all five original reports](reports.zip) · [Read the responses](CHANGELOG_REFEREE.md) · [Original file digests](REVIEWED.sha256)

Five isolated, automated readings used the same review system. Each received an anonymous article source and its calculation package, including the generated data. No reading had access to the others, author guidance, external sources or execution tools. The reports are preserved verbatim, including their punctuation. Typesetting and numerical reproduction were separate. This preprint has not undergone human journal peer review.

| Files in the archive | Anonymous source | Assessment of the mathematics |
| --- | --- | --- |
| `round01.md`, `round11.md`, `round12.md` | proof01 | Accept with narrowed scope |
| `round02.md` | proof05 | Accept |
| `round03.md` | proof06 | Accept |

The final reading covered [this source](../paper/main.tex), SHA-256 `b1164a66a43f1ae15bf8b3dbefe7fa51b59de73248436ba201464e977ba53df8`. The corresponding [anonymous PDF](../paper/main.pdf) has SHA-256 `850244f448e6771dadf2b5b94f9a784d038ab14c8d591b11b048c1725ed1defd`. Jonathan Washburn’s name, affiliation and date were restored on page 1 for publication, along with the PDF author field. No scientific content changed.

All five reports gave the separate engineering assessment “SALVAGEABLE COMPONENT”. The mathematics concerns the specified models. The reports do not establish efficient recovery, resistance to noise or a physical implementation of the transfer.

## Verify the original files

From the root of a fresh standalone copy, extract the five files and compare all 22 items with the original digest list.

```sh
python3 -I -B -m zipfile -e referee/reports.zip referee
sha256sum -c referee/REVIEWED.sha256
```

The original digest list itself has SHA-256 `df06d94b195100bbf65ab26d3196a87094555dd3063c89fe6490ba607c7fcb50`.
