/-
Census of compiled declarations.  For each module in a list, read its compiled data at the private level and print one
line per declaration:  <name> TAB <module> TAB <kind> TAB <safe|unsafe|partial> TAB <type hash> TAB <value hash>
Kinds: thm, def, opaque, axiom, induct, ctor, rec, quot.  Nothing is checked here; the output is used to count what a
kernel replay submits (Lean's `replay` skips unsafe and partial constants, and a map keyed by name keeps one copy).
Run: lean --run F386Census.lean <file with one module name per line> <output file>
-/
import Lean.CoreM
open Lean

def kindOf : ConstantInfo → String
  | .thmInfo _ => "thm" | .defnInfo _ => "def" | .opaqueInfo _ => "opaque" | .axiomInfo _ => "axiom"
  | .inductInfo _ => "induct" | .ctorInfo _ => "ctor" | .recInfo _ => "rec" | .quotInfo _ => "quot"

unsafe def main (args : List String) : IO UInt32 := do
  let [listFile, outFile] := args | IO.eprintln "usage: <list> <output>"; return 2
  initSearchPath (← findSysroot)
  let h ← IO.FS.Handle.mk outFile .write
  for m in (← IO.FS.lines listFile).filter (· ≠ "") do
    let mFile ← findOLean m.toName
    let mut fnames := #[mFile]
    let sFile := OLeanLevel.server.adjustFileName mFile
    if (← sFile.pathExists) then
      fnames := fnames.push sFile
      let pFile := OLeanLevel.private.adjustFileName mFile
      if (← pFile.pathExists) then fnames := fnames.push pFile
    let parts ← readModuleDataParts fnames
    if hp : parts.size = 0 then throw <| IO.userError s!"no data {m}" else
    let mut buf := ""
    for name in parts[parts.size-1].1.constNames, ci in parts[parts.size-1].1.constants do
      let safety := if ci.isUnsafe then "unsafe" else if ci.isPartial then "partial" else "safe"
      let v := match ci.value? (allowOpaque := true) with | some e => toString e.hash | none => "-"
      buf := buf ++ s!"{name}\t{m}\t{kindOf ci}\t{safety}\t{ci.type.hash}\t{v}\n"
    h.putStr buf
  h.flush
  return 0
