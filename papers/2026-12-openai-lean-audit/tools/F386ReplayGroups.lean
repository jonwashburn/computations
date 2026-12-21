/-
Grouped kernel replay (see f386_replay_groups.py for the plan and why it is sound).
Run:  lean --run F386ReplayGroups.lean <plan dir> <file listing group numbers> <output file>
For each group: load the outside modules the group imports (private level), read every declaration
of the group's modules from their compiled files, and add them to that environment through the
kernel with `Lean.Kernel.Environment.replay`.
Output lines: OK <group> <modules> <declarations>   or   FAIL <group> <message>
-/
import Lean.CoreM
import Lean.Replay
open Lean

unsafe def replayGroup (dir : System.FilePath) (g : String) : IO (Nat × Nat) := do
  let mods := ((← IO.FS.lines (dir / s!"g_{g}.mods")).filter (· ≠ "")).map String.toName
  let imps := ((← IO.FS.lines (dir / s!"g_{g}.imports")).filter (· ≠ "")).map String.toName
  let env ← importModules (imps.map fun m => { module := m }) {} (trustLevel := 0)
    (loadExts := false) (level := OLeanLevel.private)
  let mut consts : Std.HashMap Name ConstantInfo := {}
  for module in mods do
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
    for name in parts[parts.size-1].1.constNames, ci in parts[parts.size-1].1.constants do
      consts := consts.insert name ci
  let n := consts.size
  discard <| env.toKernelEnv.replay consts
  env.freeRegions
  return (mods.size, n)

unsafe def main (args : List String) : IO UInt32 := do
  let [dir, listFile, outFile] := args | IO.eprintln "usage: <plan dir> <group list> <output>"; return 2
  initSearchPath (← findSysroot)
  let h ← IO.FS.Handle.mk outFile .append
  let mut bad := 0
  for g in (← IO.FS.lines listFile).filter (· ≠ "") do
    try
      let (m, n) ← replayGroup dir g
      h.putStrLn s!"OK {g} {m} {n}"
    catch e =>
      bad := bad + 1
      h.putStrLn s!"FAIL {g} {(toString e).replace "\n" " "}"
    h.flush
  return (if bad == 0 then 0 else 1)
