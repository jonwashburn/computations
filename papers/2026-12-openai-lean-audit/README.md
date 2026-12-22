# The December 19 Lean proofs: scripts, receipts and Lean checks

Files behind the technical note *The December 19 Lean proofs: what they state, what the kernel accepted, and what they share* (Distinction Labs, December 21, 2026). Version 1 is [doi:10.67347/pith.preprint.2026.000127](https://doi.org/10.67347/pith.preprint.2026.000127); this folder belongs to version 1.1.

The note audits the Lean proofs OpenAI released on December 19, 2026: [github.com/openai/math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`. None of OpenAI's files are copied here. The scripts fetch nothing and read the public commit from your own clone.

| Folder | What it holds |
|---|---|
| `tools/` | the build driver, the sandbox, the statement comparisons, the closure walker, the kernel replays, the export and the second checker, the declaration census, the text scan and the planted faults |
| `receipts/` | the output of our run: axiom printouts, statement matches, replay results, counts and input digests |
| `checks/` | the Lean files that test the statement files, each with the log of its compilation |

`SHA256SUMS` lists every file.

## What you need

A Linux machine with bubblewrap, Python 3.9 or later and Lean v4.34.1 (through elan). Our build used 30 cores, peaked at 38 GB of memory and took 42 minutes. Loading the largest closure maps about 60,000 files into one process, so raise `vm.max_map_count` above its default of 65,530 (we used 1,048,576). The second checker also needs a Rust toolchain (we used rustc 1.100.1), Python with numpy, about 35 GB of disk for the exported files and a machine with well over 60 GB of memory if the exports run side by side as ours did.

```
export R=$HOME/lean-audit MATHLIB=$HOME/mathlib4
mkdir -p $R/src $R/build/home $R/out && cp -r tools $R/
git clone https://github.com/openai/math $R/src/openai_math
git -C $R/src/openai_math checkout 25d68c071b4859f800ddbe07a3d51f37830104d2
git clone https://github.com/n-yamaguchi-0729/ClassFieldTheory $R/src/ClassFieldTheory
git -C $R/src/ClassFieldTheory checkout 2eb22d6485af45f29c5219de6c49f196a61c4f49
git -C $R/src/ClassFieldTheory apply $R/src/openai_math/lean/patches/ClassFieldTheory-lean4341.patch
git clone https://github.com/leanprover-community/mathlib4 $MATHLIB
git -C $MATHLIB checkout d13f23b723b8a846827a245b89c10fc7d3f11612 && (cd $MATHLIB && lake exe cache get)
cd $R
```

The second checker and the exporter are two outside programs, built before anything runs in the sandbox:

```
mkdir -p $R/second_checker $R/build/second/bin && cd $R/second_checker
git clone https://github.com/ammkrn/nanoda_lib && git -C nanoda_lib checkout 7aa17cf6d5aca6a298db935f5a317076db2d1e25
git clone https://github.com/leanprover/lean4export && git -C lean4export checkout 076e8e57707e813375e8f9da8bf989799ace9680
(cd nanoda_lib && cargo build --release --locked)
(cd lean4export && echo "leanprover/lean4:v4.34.1" > lean-toolchain && lake build)
cp nanoda_lib/target/release/nanoda_bin lean4export/.lake/build/bin/lean4export $R/build/second/bin/ && cd $R
```

Inside the sandbox `$R/build` appears as `/work` and `$R/tools` as `/tools`.

## The steps

| Step | Command | Receipt |
|---|---|---|
| Planted faults (a one-minute test of the whole setup) | `tools/f386_sandbox.sh /tools/f386_decoys.sh`, then `tools/f386_sandbox.sh /tools/f386_decoy_permodule.sh` and `tools/f386_sandbox.sh /tools/f386_decoy_grouped.sh` | `planted_faults.txt`, `planted_fault_per_module_tool.txt`, `planted_fault_grouped_tool.txt` |
| Changes planted in the real function-field statement (about ten minutes, 90 GB; after the build) | `tools/f386_sandbox.sh env OPTS=-DautoImplicit=false /tools/f386_decoys_large.sh` | `planted_changes_real_statement.txt` |
| Build | `tools/f386_sandbox.sh /tools/f386_run_build.sh logs_main <the four solution modules and five statement modules, comma separated> 26 2` | `BUILD_SUMMARY.json`, `build_status_per_module.tsv.gz` (module, state, wall seconds, exit code, peak memory in kB, CPU seconds) |
| Axioms, statement match, closure | `tools/f386_sandbox.sh /tools/f386_post.sh` | `axioms_*.txt`, `match_*.txt`, `ENDPOINTS.json` |
| Hidden-name differences | `tools/f386_sandbox.sh /tools/f386_binderdiff_all.sh` | `naming_differences.txt` |
| Shared core | `python3 -I tools/f386_shared_core.py build/extract` | `shared_core.txt` |
| Replay, one pass per cone | `lean --run /tools/F386ReplayFresh.lean <root modules> <output prefix>` in the sandbox | `SHAAV.result.txt`, `SHAFIN.result.txt`, `REF.result.txt` |
| Replay, in groups | plan with `tools/f386_replay_groups.py`, run with `tools/f386_replay_groups.sh` in the sandbox; we used groups of 150 modules | `replay_groups.txt`, `replay_group_plan.txt.gz` |
| Census of every compiled declaration | list the modules in `build/replay_modules.txt`, split it into `build/census/part_00` to `part_09`, run `tools/f386_census.sh` in the sandbox, then `python3 -I tools/f386_census_report.py $R` | `declaration_census.txt` |
| Declarations with the kernel's `partial` flag | `python3 -I tools/f386_partials.py $R <file with the names of the 19,781 modules>`, after the census | `partial_declarations.txt` |
| Copies of names declared more than once | `tools/f386_sandbox.sh /tools/f386_dupcompare.sh` | `duplicate_copies.txt` |
| Replay of single modules | `lean --run /tools/F386ReplayCount.lean <file with module names> <output>` in the sandbox | `replay_modules_with_differing_copies.txt`, `replay_duplicate_name_modules.txt`, `replay_statement_modules.txt` |
| Second checker, controls (a minute, after the planted faults) | `tools/f386_sandbox.sh /tools/f386_second_decoys.sh` | `second_checker.txt` |
| Second checker, the six theorems and the Selmer corank theorem | `tools/f386_sandbox.sh /tools/f386_second_exports.sh` (ten minutes), then for each of `BSD`, `ShaFiniteness`, `ShaAV`, `FunctionField` and `Selmer`: `tools/f386_sandbox.sh /tools/f386_nanoda.sh <name> 24` (one to three minutes each) and `tools/f386_sandbox.sh /tools/f386_export_summary.sh <name>` | `second_checker.txt` |
| Second checker, a broken proof in the real function-field file | `tools/f386_sandbox.sh python3 -I /tools/f386_break_export.py /work/second/FunctionField.ndjson /work/second/FF_broken.ndjson`, then `tools/f386_sandbox.sh /tools/f386_nanoda.sh FF_broken 24` | `second_checker.txt` |
| Are the exported theorems those of the statement files? | `tools/f386_sandbox.sh /tools/f386_statement_exports.sh`, `tools/f386_sandbox.sh /tools/f386_statement_decoys.sh` (after the changes planted in the real statement), then `tools/f386_second_compare.sh` and `tools/f386_second_report.sh` outside the sandbox | `second_checker_statements.txt` |
| Text scan | `python3 -I tools/f386_hygiene.py --status build/logs_main/status.tsv --config tools/f386_cfg.json --out out/hygiene --map /src=$R/src/openai_math/lean --map /cft=$R/src/ClassFieldTheory` | `text_scan.json` |
| Mathlib against a fresh download | put a second checkout with its own cache in `$R/mathlib_fresh`, run `tools/f386_mathlib_hashes.sh` | `mathlib_hash_comparison.txt` |

The build roots are `OAI.NumberTheory.BSD.WeakBSD`, `OAI.NumberTheory.ShaFiniteness.Comparator`, `OAI.NumberTheory.ShaAV.Comparator`, `OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator`, and `ComparatorChallenges.` followed by `BSD`, `ShaFiniteness`, `ShaAV`, `TateDivisorsSurface` and `FunctionFieldBSD`.

## Reading the output

- The statement comparison exits with code 1 whenever any name differs, including the hidden names Lean generates. Read two lines: `"mismatches"` must be 0, and `"problems"` may contain only entries that say "binder names or annotations only".
- Lean's replay skips functions marked `partial` and collects declarations by name. The census and the comparison of copies measure what that leaves out.
- `checks/` compiles against the statement files, so build those first and use `tools/f386_lean_check.sh`.
- The comparison tool used on December 20 listed a changed theorem statement under `problems` without adding it to `mismatches`. The planted changes showed this, the tool here counts it, and the five comparisons were rerun with the same result (`match_*_rerun.txt`).
- `declaration_census.txt` says 20,751 of 20,799 modules because the other 48 only import modules and declare nothing.
- In `duplicate_copies.txt`, `same_statement` is literal equality, so copies that differ only in hidden names are marked `false` too. `declaration_census.txt` compares structural hashes, which ignore those names: no copy differs in its statement, and 27 names differ in their proof.
- `mathlib_hash_comparison.txt` gives the number of extra files in the Mathlib folder we used and omits their names. They came from unrelated work, and no audited module imports them.
- Two long receipts, the group plan and the per-module build log, are compressed.

- nanoda prints `Unable to print axioms` when it is not asked for a listing. The line to read is `Checked N declarations with no typechecker errors`; an axiom outside the three named in the settings stops the run, as the controls show.
- The changed definition among the small planted faults is a correct proof of a weaker statement, so a type checker accepts it. The statement comparisons are what catch it.

## Versions

- **`2026-12-openai-lean-audit-v1`** is the folder as it stood when version 1 of the paper was submitted.
- **`2026-12-openai-lean-audit-v1.1`** adds the second checker (nanoda), the comparison of the exported statements, `receipts/partial_declarations.txt`, and `checks/library_theorems/Statements.lean`, which prints the two library theorems that have no statement file. It also runs the planted kernel bypass through every replay tool from an empty folder, and drops two items from `checks/function_field_geometry/L1.lean` that did not compile in version 1; both are proved in `L2.lean`, where they already stood.

**The two counts of `partial`.** The text scan counts 234 places where a person wrote `partial def`. The replay skips 679 declarations that carry the kernel's `partial` flag, and every one of them is a helper named `_unsafe_rec` that Lean generates when it compiles a recursive function. The two numbers count different things. 580 of the 679 lie in the 19,781 modules (241 belong to functions a person marked `partial`, 339 to ordinary recursive definitions) and 99 in the other modules we replayed. `receipts/partial_declarations.txt` lists them all.

**The function-field formula.** Kato and Trihan (2003) prove it when the ℓ-primary part of the Tate-Shafarevich group is finite for some prime ℓ. The Lean statement asserts finiteness without that assumption.

## Licence

MIT, as for the rest of this repository.
