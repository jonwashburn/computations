/-
Statement match between a comparator challenge module and its solution module.

Run:  lean --run F386StatementMatch.lean <challenge module> <solution module> <theorem,names> <out.jsonl>

What it does.  It loads the challenge module and the solution module into two separate environments
in one process (both at the private level, so nothing is hidden).  Starting from each named theorem
it walks the STATEMENT closure in the challenge environment: the constants used in the theorem's
type, then for every such constant that is not from a trusted library, the constants used in its
type and, unless it is a theorem, in its value, and so on.  Theorems that occur inside the statement
closure are entered through their types only, because a proof term does not affect what a statement
means.  For every constant reached it then looks the same name up in the solution environment and
compares the two declarations:

  * kind, universe parameters and type, with `Expr.equal` (binder names and annotations count) and
    with `Expr.eqv` (alpha equivalence);
  * for definitions and opaque constants also the value and the safety;
  * for inductive types the parameters, indices, constructor list and flags; for constructors and
    recursors their data.

Constants from the trusted libraries (Init, Std, Lean, Mathlib and Mathlib's own dependencies) are
compared by type and by defining module but not entered: both environments read them from the same
compiled files.

It also checks, in the solution environment, that each named theorem is a theorem with a value.

Output: one JSON object per constant, then a summary object.  Exit code 0 iff no mismatch.
-/
import Lean
open Lean

namespace F386Match

def trustedRoots : List Name :=
  [`Init, `Std, `Lean, `Mathlib, `Batteries, `Aesop, `Qq, `ProofWidgets, `Plausible, `ImportGraph,
   `LeanSearchClient, `Cli, `Lake]

def moduleOf (env : Environment) (n : Name) : Name :=
  match env.getModuleIdxFor? n with
  | some mi => env.header.moduleNames[mi.toNat]!
  | none => `_no_module

def isTrusted (m : Name) : Bool := trustedRoots.contains m.getRoot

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

/-- Constants whose meaning the given constant depends on, as far as a statement is concerned. -/
def meaningDeps (ci : ConstantInfo) : Array Name :=
  match ci with
  | .thmInfo v => v.type.getUsedConstants
  | .axiomInfo v => v.type.getUsedConstants
  | .quotInfo v => v.type.getUsedConstants
  | .defnInfo v => v.type.getUsedConstants ++ v.value.getUsedConstants
  | .opaqueInfo v => v.type.getUsedConstants ++ v.value.getUsedConstants
  | .inductInfo v => v.type.getUsedConstants ++ v.ctors.toArray ++ v.all.toArray
  | .ctorInfo v => v.type.getUsedConstants ++ #[v.induct]
  | .recInfo v =>
    v.type.getUsedConstants ++ v.all.toArray ++
      v.rules.toArray.foldl (fun acc r => acc ++ r.rhs.getUsedConstants ++ #[r.ctor]) #[]

/-- Compare two declarations.  Returns the list of differences (empty means identical). -/
def diff (a b : ConstantInfo) (valueMatters : Bool) : Array String := Id.run do
  let mut d : Array String := #[]
  if kindOf a != kindOf b then
    return #[s!"kind {kindOf a} vs {kindOf b}"]
  if a.levelParams != b.levelParams then d := d.push "universe parameters differ"
  if !(a.type.equal b.type) then
    d := d.push (if a.type.eqv b.type then "type differs only in binder names or annotations"
                 else "TYPE DIFFERS")
  match a, b with
  | .defnInfo x, .defnInfo y =>
    if valueMatters then
      if !(x.value.equal y.value) then
        d := d.push (if x.value.eqv y.value then "value differs only in binder names or annotations"
                     else "VALUE DIFFERS")
    if x.safety != y.safety then d := d.push "safety differs"
  | .opaqueInfo x, .opaqueInfo y =>
    if !(x.value.equal y.value) then
      d := d.push (if x.value.eqv y.value then "value differs only in binder names or annotations"
                   else "VALUE DIFFERS")
    if x.isUnsafe != y.isUnsafe then d := d.push "unsafe flag differs"
  | .inductInfo x, .inductInfo y =>
    if x.numParams != y.numParams then d := d.push "numParams differs"
    if x.numIndices != y.numIndices then d := d.push "numIndices differs"
    if x.all != y.all then d := d.push "mutual block differs"
    if x.ctors != y.ctors then d := d.push "CONSTRUCTOR LIST DIFFERS"
    if x.isRec != y.isRec then d := d.push "isRec differs"
    if x.isUnsafe != y.isUnsafe then d := d.push "unsafe flag differs"
    if x.isReflexive != y.isReflexive then d := d.push "isReflexive differs"
  | .ctorInfo x, .ctorInfo y =>
    if x.induct != y.induct then d := d.push "inductive differs"
    if x.cidx != y.cidx then d := d.push "constructor index differs"
    if x.numParams != y.numParams then d := d.push "numParams differs"
    if x.numFields != y.numFields then d := d.push "numFields differs"
  | .recInfo x, .recInfo y =>
    if x.numParams != y.numParams || x.numIndices != y.numIndices || x.numMotives != y.numMotives
        || x.numMinors != y.numMinors || x.k != y.k then d := d.push "recursor data differs"
    if x.rules.length != y.rules.length then d := d.push "recursor rule count differs"
    else
      for (r, s) in x.rules.zip y.rules do
        if r.ctor != s.ctor || r.nfields != s.nfields || !(r.rhs.equal s.rhs) then
          d := d.push s!"RECURSOR RULE DIFFERS at {r.ctor}"
  | _, _ => pure ()
  return d

unsafe def run (args : List String) : IO UInt32 := do
  let [chal, sol, namesCsv, out] := args
    | IO.eprintln "usage: <challenge module> <solution module> <theorem,names> <out.jsonl>"; return 2
  initSearchPath (← findSysroot)
  let roots := ((namesCsv.splitOn ",").filter (· ≠ "")).map String.toName
  let envC ← importModules #[{ module := chal.toName }] {} (trustLevel := 1024) (loadExts := false)
    (level := OLeanLevel.private)
  let envS ← importModules #[{ module := sol.toName }] {} (trustLevel := 1024) (loadExts := false)
    (level := OLeanLevel.private)
  let h ← IO.FS.Handle.mk out .write
  let mut seen : Std.HashSet Name := {}
  let mut queue : Array Name := #[]
  let mut problems : Array String := #[]
  let mut nEntered := 0
  let mut nLibrary := 0
  let mut nIdentical := 0
  let mut nBinderOnly := 0
  let mut nMismatch := 0
  let mut rootInfo : Array Json := #[]
  for r in roots do
    match envC.find? r, envS.find? r with
    | none, _ => problems := problems.push s!"root {r} missing in the challenge environment"; nMismatch := nMismatch + 1
    | _, none => problems := problems.push s!"root {r} missing in the solution environment"; nMismatch := nMismatch + 1
    | some c, some s =>
      let isThm := match s with | .thmInfo _ => true | _ => false
      let hasValue := match s with
        | .thmInfo v => v.value.getUsedConstants.size > 0 || !v.value.isSort
        | _ => false
      let usesSorry := match s with
        | .thmInfo v => v.value.getUsedConstants.contains ``sorryAx
        | _ => false
      if !isThm then problems := problems.push s!"root {r} is a {kindOf s} in the solution, not a theorem"
      if usesSorry then problems := problems.push s!"root {r}: the solution's proof term names sorryAx directly"
      rootInfo := rootInfo.push (Json.mkObj [
        ("name", toString r), ("challenge_module", toString (moduleOf envC r)),
        ("solution_module", toString (moduleOf envS r)), ("challenge_kind", kindOf c),
        ("solution_kind", kindOf s), ("solution_has_value", hasValue),
        ("type_equal", c.type.equal s.type), ("type_alpha_equivalent", c.type.eqv s.type),
        ("universe_params_equal", c.levelParams == s.levelParams)])
      if !(c.type.eqv s.type) then
        problems := problems.push s!"ROOT STATEMENT DIFFERS: {r}"
        nMismatch := nMismatch + 1
      else if !(c.type.equal s.type) then
        problems := problems.push s!"root {r}: statement differs in binder names or annotations only"
      if c.levelParams != s.levelParams then
        problems := problems.push s!"root {r}: universe parameters differ"
      for x in c.type.getUsedConstants do
        if !seen.contains x then
          seen := seen.insert x
          queue := queue.push x
  let mut i := 0
  while i < queue.size do
    let n := queue[i]!
    i := i + 1
    let some c := envC.find? n
      | problems := problems.push s!"{n} not found in the challenge environment"; continue
    let mC := moduleOf envC n
    let some s := envS.find? n
      | do
        problems := problems.push s!"MISSING IN SOLUTION: {n} (challenge module {mC})"
        nMismatch := nMismatch + 1
        h.putStrLn (Json.compress (Json.mkObj [("n", toString n), ("k", kindOf c),
          ("mc", toString mC), ("status", "missing_in_solution")]))
        continue
    let mS := moduleOf envS n
    if isTrusted mC then
      nLibrary := nLibrary + 1
      let ok := mC == mS && c.type.equal s.type
      if !ok then
        problems := problems.push s!"LIBRARY CONSTANT DIFFERS: {n} ({mC} vs {mS})"
        nMismatch := nMismatch + 1
      h.putStrLn (Json.compress (Json.mkObj [("n", toString n), ("k", kindOf c),
        ("mc", toString mC), ("ms", toString mS), ("library", true),
        ("status", if ok then "same_library_constant" else "LIBRARY_MISMATCH")]))
    else
      nEntered := nEntered + 1
      if isTrusted mS then
        problems := problems.push s!"{n}: challenge-defined constant resolves to a library module {mS} in the solution"
      match c with
      | .axiomInfo _ => problems := problems.push s!"AXIOM IN STATEMENT CLOSURE: {n}"
      | _ => pure ()
      let valueMatters := match c with | .thmInfo _ => false | _ => true
      let ds := diff c s valueMatters
      let hard := ds.filter (fun x => !(x.endsWith "binder names or annotations"))
      let status :=
        if ds.isEmpty then "identical"
        else if hard.isEmpty then "binder_names_or_annotations_only"
        else "MISMATCH"
      if ds.isEmpty then nIdentical := nIdentical + 1
      else if hard.isEmpty then nBinderOnly := nBinderOnly + 1
      else
        nMismatch := nMismatch + 1
        problems := problems.push s!"MISMATCH {n}: {ds}"
      let proofEqual : Json := match c, s with
        | .thmInfo x, .thmInfo y => Json.bool (x.value.equal y.value)
        | _, _ => Json.null
      h.putStrLn (Json.compress (Json.mkObj [("n", toString n), ("k", kindOf c),
        ("mc", toString mC), ("ms", toString mS), ("library", false), ("status", status),
        ("differences", Json.arr (ds.map Json.str)), ("proof_terms_equal", proofEqual)]))
      for x in meaningDeps c do
        if !seen.contains x then
          seen := seen.insert x
          queue := queue.push x
  let summary := Json.mkObj [("summary", Json.mkObj [
    ("challenge_module", chal), ("solution_module", sol),
    ("roots", Json.arr rootInfo),
    ("statement_closure_constants", queue.size),
    ("challenge_defined_constants_entered", nEntered),
    ("library_constants_reached", nLibrary),
    ("identical", nIdentical),
    ("differ_in_binder_names_or_annotations_only", nBinderOnly),
    ("mismatches", nMismatch),
    ("problems", Json.arr (problems.map Json.str))])]
  h.putStrLn (Json.compress summary)
  h.flush
  IO.println (Json.pretty summary)
  return (if problems.isEmpty then 0 else 1)

end F386Match

unsafe def main (args : List String) : IO UInt32 := F386Match.run args
