# The December 19 Lean proofs: scripts, receipts and Lean checks

Files behind the technical note *The December 19 Lean proofs: what they state, what the kernel accepted, and what they share* (Distinction Labs, December 21, 2026), [doi:10.67347/pith.preprint.2026.000127](https://doi.org/10.67347/pith.preprint.2026.000127).

The note audits the Lean proofs OpenAI released on December 19, 2026: [github.com/openai/math](https://github.com/openai/math/tree/25d68c071b4859f800ddbe07a3d51f37830104d2) at commit `25d68c071b4859f800ddbe07a3d51f37830104d2`. None of OpenAI's files are copied here. The scripts fetch nothing and read the public commit from your own clone.

| Folder | What it holds |
|---|---|
| `tools/` | the build driver, the sandbox, the statement comparison, the closure walker, the kernel replays, the declaration census, the text scan and the planted faults |
| `receipts/` | the output of our run: axiom printouts, statement matches, replay results, counts and input digests |
| `checks/` | the Lean files that test the statement files, each with the log of its compilation |

`SHA256SUMS` lists every file.

## What you need

A Linux machine with bubblewrap, Python 3.9 or later and Lean v4.34.1 (through elan). Our build used 30 cores, peaked at 38 GB of memory and took 42 minutes. Loading the largest closure maps about 60,000 files into one process, so raise `vm.max_map_count` above its default of 65,530 (we used 1,048,576).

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

Inside the sandbox `$R/build` appears as `/work` and `$R/tools` as `/tools`.

## The steps

| Step | Command | Receipt |
|---|---|---|
| Planted faults (a one-minute test of the whole setup) | `tools/f386_sandbox.sh /tools/f386_decoys.sh`, then `tools/f386_sandbox.sh /tools/f386_decoy_permodule.sh` | `planted_faults.txt`, `planted_fault_per_module_tool.txt`, `planted_fault_grouped_tool.txt` |
| Changes planted in the real function-field statement (about ten minutes, 90 GB; after the build) | `tools/f386_sandbox.sh env OPTS=-DautoImplicit=false /tools/f386_decoys_large.sh` | `planted_changes_real_statement.txt` |
| Build | `tools/f386_sandbox.sh /tools/f386_run_build.sh logs_main <the four solution modules and five statement modules, comma separated> 26 2` | `BUILD_SUMMARY.json`, `build_status_per_module.tsv.gz` (module, state, wall seconds, exit code, peak memory in kB, CPU seconds) |
| Axioms, statement match, closure | `tools/f386_sandbox.sh /tools/f386_post.sh` | `axioms_*.txt`, `match_*.txt`, `ENDPOINTS.json` |
| Hidden-name differences | `tools/f386_sandbox.sh /tools/f386_binderdiff_all.sh` | `naming_differences.txt` |
| Shared core | `python3 -I tools/f386_shared_core.py build/extract` | `shared_core.txt` |
| Replay, one pass per cone | `lean --run /tools/F386ReplayFresh.lean <root modules> <output prefix>` in the sandbox | `SHAAV.result.txt`, `SHAFIN.result.txt`, `REF.result.txt` |
| Replay, in groups | plan with `tools/f386_replay_groups.py`, run with `tools/f386_replay_groups.sh` in the sandbox; we used groups of 150 modules | `replay_groups.txt`, `replay_group_plan.txt.gz` |
| Census of every compiled declaration | list the modules in `build/replay_modules.txt`, split it into `build/census/part_00` to `part_09`, run `tools/f386_census.sh` in the sandbox, then `python3 -I tools/f386_census_report.py $R` | `declaration_census.txt` |
| Copies of names declared more than once | `tools/f386_sandbox.sh /tools/f386_dupcompare.sh` | `duplicate_copies.txt` |
| Replay of single modules | `lean --run /tools/F386ReplayCount.lean <file with module names> <output>` in the sandbox | `replay_modules_with_differing_copies.txt`, `replay_duplicate_name_modules.txt`, `replay_statement_modules.txt` |
| Text scan | `python3 -I tools/f386_hygiene.py --status build/logs_main/status.tsv --config tools/f386_cfg.json --out out/hygiene --map /src=$R/src/openai_math/lean --map /cft=$R/src/ClassFieldTheory` | `text_scan.json` |
| Mathlib against a fresh download | put a second checkout with its own cache in `$R/mathlib_fresh`, run `tools/f386_mathlib_hashes.sh` | `mathlib_hash_comparison.txt` |

The build roots are `OAI.NumberTheory.BSD.WeakBSD`, `OAI.NumberTheory.ShaFiniteness.Comparator`, `OAI.NumberTheory.ShaAV.Comparator`, `OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator`, and `ComparatorChallenges.` followed by `BSD`, `ShaFiniteness`, `ShaAV`, `TateDivisorsSurface` and `FunctionFieldBSD`.

## Reading the output

- The statement comparison exits with code 1 whenever any name differs, including the hidden names Lean generates. Read two lines: `"mismatches"` must be 0, and `"problems"` may contain only entries that say "binder names or annotations only".
- Lean's replay skips functions marked `partial` and collects declarations by name. The census and the comparison of copies measure what that leaves out.
- `checks/` compiles against the statement files, so build those first and use `tools/f386_lean_check.sh`.
- The comparison tool used on December 20 listed a changed theorem statement under `problems` without adding it to `mismatches`. The planted changes showed this, the tool here counts it, and the five comparisons were rerun with the same result (`match_*_rerun.txt`).
- Two long receipts, the group plan and the per-module build log, are compressed.

## Notes after the review on Pith

- **Fixed version.** The tag `2026-12-openai-lean-audit-v1` is the folder as it stood when the paper was submitted. This section, the DOI above and `receipts/partial_declarations.txt` were added afterwards.
- **The two counts of `partial`.** The text scan counts 234 places where a person wrote `partial def`. The replay skips 679 declarations that carry the kernel's `partial` safety flag, and every one of them is a helper named `_unsafe_rec` that Lean generates when it compiles a recursive function. The two numbers count different things. 580 of the 679 lie in the 19,781 modules and 99 in the other modules we replayed. `receipts/partial_declarations.txt` lists them all.
- **Known results.** The review calls the function-field formula known, citing Kato and Trihan (2003). Their theorem assumes that the ℓ-primary part of the Tate-Shafarevich group is finite for some prime ℓ. The Lean statement asserts finiteness without that assumption.

## Licence

MIT, as for the rest of this repository.
