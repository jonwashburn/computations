/-
Every name declared in more than one compiled module: are the copies identical?  One pass over all modules at the
private level; each later copy is compared with the first (kind, universe parameters, type and value by `Expr.equal`,
constructors, recursors and inductive types by their own equality).
Run: lean --run F386DupCompare.lean <file with one module name per line> <output file>
-/
import Lean.CoreM
open Lean

def same : ConstantInfo → ConstantInfo → Bool
  | .ctorInfo a, .ctorInfo b => a == b
  | .recInfo a, .recInfo b => a == b
  | .inductInfo a, .inductInfo b => a.levelParams == b.levelParams && a.type.equal b.type && a.numParams == b.numParams &&
      a.numIndices == b.numIndices && a.all == b.all && a.ctors == b.ctors && a.isRec == b.isRec && a.numNested == b.numNested
  | a, b =>
    a.levelParams == b.levelParams && a.type.equal b.type && a.isTheorem == b.isTheorem &&
    match a.value? (allowOpaque := true), b.value? (allowOpaque := true) with
    | some x, some y => x.equal y
    | none, none => true
    | _, _ => false

unsafe def main (args : List String) : IO UInt32 := do
  let [listFile, outFile] := args | return 2
  initSearchPath (← findSysroot)
  let h ← IO.FS.Handle.mk outFile .write
  let mut owner : Std.HashMap Name (Name × ConstantInfo) := {}
  let mut nAll := 0; let mut nSame := 0; let mut nDiff := 0; let mut nType := 0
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
    for name in parts[parts.size-1].1.constNames, ci in parts[parts.size-1].1.constants do
      if ci.isPartial || ci.isUnsafe then continue
      nAll := nAll + 1
      match owner[name]? with
      | none => owner := owner.insert name (m.toName, ci)
      | some (m0, c0) =>
        if same c0 ci then nSame := nSame + 1
        else
          nDiff := nDiff + 1
          let ty := c0.type.equal ci.type && c0.levelParams == ci.levelParams
          unless ty do nType := nType + 1
          h.putStrLn s!"DIFF\t{m0}\t{m}\ttheorems={c0.isTheorem && ci.isTheorem}\tsame_statement={ty}\t{name}"
  h.putStrLn s!"TOTAL safe declarations {nAll}; distinct names {owner.size}; later copies identical to the first {nSame}; later copies that differ {nDiff}; of these with a different statement {nType}"
  return 0
