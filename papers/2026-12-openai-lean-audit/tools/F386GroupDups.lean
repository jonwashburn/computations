/-
For each group of a grouped-replay plan, list declaration names that occur in more than one module of
the group.  The grouped replay collects a group's declarations in a map keyed by name, so a name
declared by two modules of one group would be replayed once only; this check finds every such case.
Run: lean --run F386GroupDups.lean <plan dir> <number of groups> <output file>
-/
import Lean.CoreM
open Lean

unsafe def main (args : List String) : IO UInt32 := do
  let [dir, nStr, outFile] := args | return 2
  initSearchPath (← findSysroot)
  let h ← IO.FS.Handle.mk outFile .write
  let mut total := 0
  for g in [0:nStr.toNat!] do
    let mods := ((← IO.FS.lines (System.FilePath.mk dir / s!"g_{g}.mods")).filter (· ≠ "")).map String.toName
    let mut owner : Std.HashMap Name Name := {}
    let mut dups : Array String := #[]
    let mut n := 0
    for module in mods do
      let mFile ← findOLean module
      let mut fnames := #[mFile]
      let sFile := OLeanLevel.server.adjustFileName mFile
      if (← sFile.pathExists) then
        fnames := fnames.push sFile
        let pFile := OLeanLevel.private.adjustFileName mFile
        if (← pFile.pathExists) then fnames := fnames.push pFile
      let parts ← readModuleDataParts fnames
      if hp : parts.size = 0 then throw <| IO.userError "no data" else
      for name in parts[parts.size-1].1.constNames do
        n := n + 1
        match owner[name]? with
        | some m => dups := dups.push s!"{name} in {m} and {module}"
        | none => owner := owner.insert name module
    total := total + dups.size
    h.putStrLn s!"group {g}: modules {mods.size} declarations {n} distinct {owner.size} duplicated {dups.size}"
    for d in dups do h.putStrLn s!"   {d}"
    h.flush
  h.putStrLn s!"TOTAL duplicated names across all groups: {total}"
  return 0
