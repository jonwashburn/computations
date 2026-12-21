/-
Kernel replay of a whole solution cone in one pass.

Run:  lean --run F386ReplayFresh.lean <comma-separated root modules> <output prefix>

It loads the root modules with everything they import (private level, so proofs are present), takes
every constant that was declared in a module of the audited trees (OAI, ComparatorChallenges,
ValuedFieldTheory, Decoy), and adds all of them again, through the kernel, to an environment that
holds only the libraries (Mathlib, Lean, Std).  `Lean.Kernel.Environment.replay` adds each constant
after the constants it depends on, so the order of modules does not matter.  This is the toolchain's
`leanchecker --fresh` restricted to the audited trees: the libraries are trusted as compiled, and
nothing compiled from the audited trees is trusted.
Output: <prefix>.modules (the audited modules covered) and <prefix>.result (one summary line).
Exit code 0 iff the kernel accepted every constant.
-/
import Lean.CoreM
import Lean.Replay
open Lean

def audited (m : Name) : Bool :=
  [`OAI, `ComparatorChallenges, `ValuedFieldTheory, `Decoy].contains m.getRoot

unsafe def main (args : List String) : IO UInt32 := do
  let [rootsCsv, pref] := args | IO.eprintln "usage: <roots> <output prefix>"; return 2
  initSearchPath (← findSysroot)
  let roots := ((rootsCsv.splitOn ",").filter (· ≠ "")).map String.toName
  let t0 ← IO.monoMsNow
  let env ← importModules (roots.toArray.map fun m => { module := m }) {} (trustLevel := 0)
    (loadExts := false) (level := OLeanLevel.private)
  let modNames := env.header.moduleNames
  let mut consts : Std.HashMap Name ConstantInfo := {}
  let mut nLib := 0
  for (n, ci) in env.constants.map₁ do
    match env.getModuleIdxFor? n with
    | some mi =>
      if audited modNames[mi.toNat]! then consts := consts.insert n ci else nLib := nLib + 1
    | none => nLib := nLib + 1
  let mods := modNames.filter audited
  IO.FS.writeFile (pref ++ ".modules") (String.intercalate "\n" (mods.toList.map toString) ++ "\n")
  let t1 ← IO.monoMsNow
  IO.println s!"loaded: {modNames.size} modules, {mods.size} audited; constants to replay {consts.size}; library constants {nLib}; load {t1 - t0} ms"
  let base ← importModules #[{ module := `Mathlib }, { module := `Lean }, { module := `Std }] {}
    (trustLevel := 0) (loadExts := false) (level := OLeanLevel.private)
  let t2 ← IO.monoMsNow
  IO.println s!"library environment loaded in {t2 - t1} ms; replaying"
  try
    discard <| base.toKernelEnv.replay consts
    let t3 ← IO.monoMsNow
    let line := s!"OK roots={rootsCsv} audited_modules={mods.size} constants_replayed={consts.size} kernel_ms={t3 - t2}"
    IO.FS.writeFile (pref ++ ".result") (line ++ "\n")
    IO.println line
    return 0
  catch e =>
    let line := s!"FAIL roots={rootsCsv} audited_modules={mods.size} constants={consts.size} error={(toString e).replace "\n" " "}"
    IO.FS.writeFile (pref ++ ".result") (line ++ "\n")
    IO.println line
    return 1
