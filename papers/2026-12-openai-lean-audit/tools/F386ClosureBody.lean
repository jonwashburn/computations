/-
Kernel-term dependency closure of chosen root constants, written as JSON lines.

This is the body of a NON-module Lean file; `oai_closure.sh` prepends `import Lean` and the
`import` lines of the root modules.  A non-module importer loads every imported module at its
private level, so theorem bodies of `module` files are available (checked at run time: the
summary line reports how many internal theorems came with a value).

Environment variables: T2_ROOTS (comma-separated fully qualified constant names), T2_OUT (file).
Each line: {"i":idx,"n":name,"m":module,"k":kind,"p":bfs-parent idx,"int":bool,
            "d":[internal deps idx...],"xd":number of external deps,"nv":consts used only in the value}
Last line: {"summary":{...}} with the axioms found in the closure (the content of `#print axioms`).
-/
open Lean Elab Command

namespace T2Closure

def isInternal (m : Name) : Bool :=
  m.getRoot == `OAI || m.getRoot == `ComparatorChallenges || m.getRoot == `ValuedFieldTheory

def kindOf (ci : ConstantInfo) : String :=
  match ci with
  | .axiomInfo _ => "axiom"
  | .defnInfo _ => "def"
  | .thmInfo _ => "thm"
  | .opaqueInfo _ => "opaque"
  | .quotInfo _ => "quot"
  | .inductInfo _ => "inductive"
  | .ctorInfo _ => "ctor"
  | .recInfo _ => "rec"

def run : CommandElabM Unit := do
  let env ← getEnv
  let rootsStr := (← (IO.getEnv "T2_ROOTS" : IO _)).getD ""
  let out := (← (IO.getEnv "T2_OUT" : IO _)).getD "closure.jsonl"
  let roots := ((rootsStr.splitOn ",").filter (· ≠ "")).map String.toName
  let h ← IO.FS.Handle.mk out .write
  let modNames := env.header.moduleNames
  let mut ids : Std.HashMap Name Nat := {}
  let mut order : Array Name := #[]
  let mut parent : Array Nat := #[]
  let mut missing : Array String := #[]
  for r in roots do
    match env.find? r with
    | none => missing := missing.push (toString r)
    | some _ =>
      if !ids.contains r then
        ids := ids.insert r order.size
        parent := parent.push order.size
        order := order.push r
  let mut i := 0
  while i < order.size do
    let n := order[i]!
    if let some ci := env.find? n then
      for c in ci.getUsedConstantsAsSet.toArray do
        if !ids.contains c then
          ids := ids.insert c order.size
          parent := parent.push i
          order := order.push c
    i := i + 1
  let mut nInt := 0
  let mut nIntThm := 0
  let mut nIntThmWithValue := 0
  let mut axioms : Array String := #[]
  let mut extRoots : Std.HashMap String Nat := {}
  let mut intMods : Std.HashMap Name Nat := {}
  let mut noModule := 0
  for j in [0:order.size] do
    let n := order[j]!
    let some ci := env.find? n | continue
    let modName : Name := match env.getModuleIdxFor? n with
      | some mi => modNames[mi.toNat]!
      | none => `_no_module
    if modName == `_no_module then noModule := noModule + 1
    if let .axiomInfo _ := ci then axioms := axioms.push (toString n)
    let internal := isInternal modName
    if internal then
      nInt := nInt + 1
      intMods := intMods.insert modName (intMods.getD modName 0 + 1)
      let tyC := ci.type.getUsedConstantsAsSet
      let allC := ci.getUsedConstantsAsSet
      let mut deps : Array Json := #[]
      let mut xd := 0
      let mut nv := 0
      for c in allC.toArray do
        if !tyC.contains c then nv := nv + 1
        let cm : Name := match env.getModuleIdxFor? c with
          | some mi => modNames[mi.toNat]!
          | none => `_no_module
        if isInternal cm then
          deps := deps.push (Json.num (ids.getD c 0))
        else xd := xd + 1
      if let .thmInfo _ := ci then
        nIntThm := nIntThm + 1
        if nv > 0 then nIntThmWithValue := nIntThmWithValue + 1
      h.putStrLn (Json.compress (Json.mkObj [
        ("i", Json.num j), ("n", toString n), ("m", toString modName), ("k", kindOf ci),
        ("p", Json.num parent[j]!), ("int", true), ("d", Json.arr deps), ("xd", Json.num xd),
        ("nv", Json.num nv)]))
    else
      let r := toString modName.getRoot
      extRoots := extRoots.insert r (extRoots.getD r 0 + 1)
      h.putStrLn (Json.compress (Json.mkObj [
        ("i", Json.num j), ("n", toString n), ("m", toString modName), ("k", kindOf ci),
        ("p", Json.num parent[j]!), ("int", false)]))
  let extJ := Json.mkObj (extRoots.toList.map fun (k, v) => (k, Json.num v))
  h.putStrLn (Json.compress (Json.mkObj [("summary", Json.mkObj [
    ("roots", Json.arr (roots.toArray.map fun r => Json.str (toString r))),
    ("missing_roots", Json.arr (missing.map Json.str)),
    ("closure_constants", Json.num order.size),
    ("internal_constants", Json.num nInt),
    ("internal_modules_with_a_closure_constant", Json.num intMods.size),
    ("internal_theorems", Json.num nIntThm),
    ("internal_theorems_whose_value_uses_a_constant_not_in_the_type", Json.num nIntThmWithValue),
    ("constants_without_module", Json.num noModule),
    ("external_constants_by_root", extJ),
    ("axioms_in_closure", Json.arr (axioms.map Json.str))])]))
  h.flush
  logInfo m!"closure: {order.size} constants, {nInt} internal in {intMods.size} modules; axioms {axioms}; missing roots {missing}"

#eval run

end T2Closure
