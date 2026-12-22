"""Account for the second checker's declaration counts: are all constants our closure walker reached in the export, and what is the rest?
Usage: f386_export_counts.py <export.ndjson> <closure.jsonl> [<closure.jsonl> ...]"""
import json, sys, collections, importlib.util, os
sp = importlib.util.spec_from_file_location("x", os.path.join(os.path.dirname(os.path.abspath(__file__)), "f386_statement_in_export.py")); x = importlib.util.module_from_spec(sp); sp.loader.exec_module(x)
E = x.Export(sys.argv[1]); kind = {}
for i, (k, v) in E.decl.items():
    if k == "inductive": k = next(g for g in ("types", "ctors", "recs") if any(y["name"] == i for y in v[g]))
    kind[E.name(i)[1:].replace(".#", ".")] = k
walked = set()
for f in sys.argv[2:]:
    for l in open(f):
        o = json.loads(l)
        if "n" in o and "k" in o: walked.add(o["n"].replace("«", "").replace("»", ""))
got = {n.replace("«", "").replace("»", "") for n in kind}; miss = walked - got; extra = got - walked
print(os.path.basename(sys.argv[1]), "constants in the export:", len(kind), dict(collections.Counter(kind.values())))
print("  reached by the closure walker:", len(walked), "; of these missing from the export:", len(miss), sorted(miss)[:5])
print("  in the export only:", len(extra), dict(collections.Counter(kind[n] for n in kind if n.replace("«", "").replace("»", "") in extra)))
