/-
Bounded-memory kernel replay that also counts theorems not resubmitted (same as F386Replay.lean otherwise).  For each module named in a list file, load the environment of the
module's imports and add every declaration of the module to it again through the kernel
(`Lean.Kernel.Environment.replay`), exactly as the toolchain's `leanchecker` does for one module
(the function `replayOne` below is `replayFromImports` of src/lean/LeanChecker.lean in Lean 4.34.1,
changed only to return the number of declarations).  Modules are handled one after another, so one
process never holds more than one environment; several such processes run side by side.
Run:  lean --run F386ReplayCount.lean <file with one module name per line> <output file>
Output lines:  OK <module> <number of declarations> already_present=<theorems an import already holds with the same statement>   or   FAIL <module> <message>
-/
import Lean.CoreM
import Lean.Replay
open Lean

unsafe def replayOne (module : Name) : IO (Nat × Nat) := do
  let mFile ← findOLean module
  unless (← mFile.pathExists) do
    throw <| IO.userError s!"object file '{mFile}' of module {module} does not exist"
  let mut fnames := #[mFile]
  let sFile := OLeanLevel.server.adjustFileName mFile
  if (← sFile.pathExists) then
    fnames := fnames.push sFile
    let pFile := OLeanLevel.private.adjustFileName mFile
    if (← pFile.pathExists) then
      fnames := fnames.push pFile
  let parts ← readModuleDataParts fnames
  if h : parts.size = 0 then throw <| IO.userError "failed to read module data" else
  let (mod, _) := parts[0]
  let (_, s) ← importModulesCore mod.imports |>.run
  let env ← finalizeImport s mod.imports {} 0 false false (isModule := true)
  let mut newConstants := {}
  for name in parts[parts.size-1].1.constNames, ci in parts[parts.size-1].1.constants do
    newConstants := newConstants.insert name ci
  let kenv := env.toKernelEnv
  let mut present := 0
  for (n, ci) in newConstants.toList do
    if let .thmInfo a := ci then
      if let some (.thmInfo b) := kenv.find? n then
        if a.type == b.type && a.levelParams == b.levelParams then present := present + 1
  discard <| kenv.replay newConstants
  env.freeRegions
  return (parts[parts.size-1].1.constNames.size, present)

unsafe def main (args : List String) : IO UInt32 := do
  let [listFile, outFile] := args | IO.eprintln "usage: <list file> <output file>"; return 2
  initSearchPath (← findSysroot)
  let mods := (← IO.FS.lines listFile).filter (· ≠ "")
  let h ← IO.FS.Handle.mk outFile .append
  let mut bad := 0
  for m in mods do
    try
      let (n, p) ← replayOne m.toName
      h.putStrLn s!"OK {m} {n} already_present={p}"
    catch e =>
      bad := bad + 1
      h.putStrLn s!"FAIL {m} {(toString e).replace "\n" " "}"
    h.flush
  return (if bad == 0 then 0 else 1)
