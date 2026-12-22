"""Is the theorem the second checker accepted the theorem of the statement file?
Reads two lean4export files and compares, with no Lean code, the statement of a theorem and every declaration that
statement depends on, Mathlib and Lean's core included.  Names of bound variables are ignored.  A declaration that differs
only in whether an argument is marked implicit or explicit is listed and not counted: the kernel does not look at the mark,
and an export does not preserve it, because lean4export writes one copy of expressions that are equal up to names and marks.
Usage: f386_statement_in_export.py <statement export> <solution export> <theorem> [<theorem> ...]"""
import hashlib, json, sys
import numpy as np

class Export:
    def __init__(s, path):
        s.b = np.memmap(path, dtype=np.uint8, mode="r"); G = 1 << 29
        ends = np.concatenate([np.flatnonzero(s.b[i:i + G] == 10) + i for i in range(0, len(s.b), G)])
        s.end = ends; s.start = np.concatenate([[0], ends[:-1] + 1])
        c2, c3, c4 = (s.b[np.minimum(s.start + k, len(s.b) - 1)] for k in (2, 3, 4))
        o = lambda x: ord(x)
        name = (c2 == o("i")) & (c3 == o("n")) & (c4 == o('"')); lev = (c2 == o("i")) & (c3 == o("l")) & (c4 == o('"'))
        dec = ((c2 == o("a")) & (c3 == o("x"))) | (c2 == o("d")) | (c2 == o("t")) | (c2 == o("o")) | (c2 == o("q")) | ((c2 == o("i")) & (c3 == o("n")) & (c4 == o("d")))
        meta = (c2 == o("m")) & (c3 == o("e")); s.n = np.flatnonzero(name); s.l = np.flatnonzero(lev)
        s.e = np.flatnonzero(~(name | lev | dec | meta)); s.names = {0: ""}; s.lh = {0: b"zero"}; s.eh = {}; s.uses = {}
        s.decl = {}; s.count = 0
        for i in np.flatnonzero(dec):
            r = s.rec(i); k = next(iter(r)); v = r[k]; s.count += 1
            if k == "inductive":
                for g in ("types", "ctors", "recs"):
                    for x in v[g]: s.decl[x["name"]] = (k, v)
            else: s.decl[v["name"]] = (k, v)
        s.byname = {s.name(i): i for i in s.decl}
    def rec(s, i): return json.loads(bytes(s.b[s.start[i]:s.end[i]]))
    def name(s, i):
        todo = []
        while i not in s.names:
            r = s.rec(s.n[i - 1]); assert r["in"] == i; x = r.get("str"); y = r.get("num"); p = (x or y)["pre"]
            todo.append((i, p, x["str"] if x else "#%d" % y["i"])); i = p
        for j, p, t in reversed(todo): s.names[j] = s.names[p] + "." + t
        return s.names[todo[0][0]] if todo else s.names[i]
    def lvl(s, i):
        if i not in s.lh:
            r = s.rec(s.l[i - 1]); assert r["il"] == i
            if "succ" in r: t = [b"succ", s.lvl(r["succ"])]
            elif "param" in r: t = [b"param", s.name(r["param"]).encode()]
            else: k = "max" if "max" in r else "imax"; t = [k.encode()] + [s.lvl(x) for x in r[k]]
            s.lh[i] = h(*t)
        return s.lh[i]
    def expr(s, i):
        """digest of expression i; s.uses[i] = names of the constants in it"""
        st = [i]
        while st:
            j = st[-1]
            if j in s.eh: st.pop(); continue
            r = s.rec(s.e[j]); assert r.pop("ie") == j; (k, v), = r.items(); u = set()
            kids = [v[x] for x in {"app": ("fn", "arg"), "lam": ("type", "body"), "forallE": ("type", "body"), "letE": ("type", "value", "body"), "proj": ("struct",), "mdata": ("expr",)}.get(k, ())]
            miss = [c for c in kids if c not in s.eh]
            if miss: st += miss; continue
            t = [k.encode()] + [s.eh[c] for c in kids]
            if k == "const": u.add(v["name"]); t += [s.name(v["name"]).encode()] + [s.lvl(x) for x in v["us"]]
            elif k == "sort": t.append(s.lvl(v))
            elif k in ("bvar", "natVal", "strVal"): t.append(str(v).encode())
            elif k in ("lam", "forallE"): t.append(v["binderInfo"].encode())
            elif k == "letE": t.append(str(v["nondep"]).encode())
            elif k == "proj": u.add(v["typeName"]); t += [s.name(v["typeName"]).encode(), str(v["idx"]).encode()]
            elif k not in ("app", "mdata"): raise SystemExit("unknown expression kind " + k)
            s.eh[j] = s.eh[kids[0]] if k == "mdata" else h(*t); s.uses[j] = (frozenset(u), kids); st.pop()
        return s.eh[i]
    def consts(s, i, seen, out):
        st = [i]
        while st:
            j = st.pop()
            if j in seen: continue
            seen.add(j); u, kids = s.uses[j]; out |= u; st += kids
    def differ(s, i, t, j, path="type"):
        """first places where two expressions with different digests differ"""
        if s.eh[i] == t.eh[j]: return []
        r = s.rec(s.e[i]); q = t.rec(t.e[j]); r.pop("ie"); q.pop("ie"); (k, v), = r.items(); (l, w), = q.items()
        if k != l: return [path + ": " + k + " / " + l]
        out = []
        if k in ("lam", "forallE") and v["binderInfo"] != w["binderInfo"]: out.append("%s: binder kind of %s: %s / %s" % (path, s.name(v["name"])[1:], v["binderInfo"], w["binderInfo"]))
        for x in {"app": ("fn", "arg"), "lam": ("type", "body"), "forallE": ("type", "body"), "letE": ("type", "value", "body"), "proj": ("struct",), "mdata": ("expr",)}.get(k, ()): out += s.differ(v[x], t, w[x], path + "." + x)
        return out or [path + ": " + k]
    def statement(s, thm):
        """digest of the statement, and of every declaration it depends on"""
        k, v = s.decl[s.byname["." + thm]]; assert k == "thm", k
        seen, todo, res = set(), set(), {}; root = h(s.expr(v["type"]), *[s.name(p).encode() for p in v["levelParams"]]); s.consts(v["type"], seen, todo)
        while todo:
            c = todo.pop(); n = s.name(c)
            if n in res: continue
            k, v = s.decl[c]; ex = []
            def walk(o):
                if isinstance(o, dict):
                    t = []
                    for q in sorted(o):
                        x = o[q]
                        if q in ("type", "value", "rhs"): ex.append(x); t += [q.encode(), s.expr(x)]
                        elif q in ("name", "ctor", "induct"): t += [q.encode(), s.name(x).encode()]
                        elif q in ("levelParams", "all") or (q == "ctors" and x and isinstance(x[0], int)): t += [q.encode()] + [s.name(y).encode() for y in x]
                        else: t += [q.encode(), walk(x)]
                    return h(*t)
                if isinstance(o, list): return h(*[walk(x) for x in o])
                return repr(o).encode()
            if k == "thm": v = {q: x for q, x in v.items() if q != "value"}   # a theorem used inside a definition counts by its statement
            res[n] = (k, h(k.encode(), walk(v))); new = set()
            for x in ex: s.consts(x, seen, new)
            if k == "inductive": new |= {x["name"] for g in ("types", "ctors", "recs") for x in v[g]}
            todo |= new
        return root, res

def h(*parts):
    m = hashlib.sha256()
    for p in parts: m.update(len(p).to_bytes(4, "big")); m.update(p)
    return m.digest()

if __name__ == "__main__":
    a, b, *T = sys.argv[1:]; A, B = Export(a), Export(b); bad = 0
    for t in T:
        ra, da = A.statement(t); rb, db = B.statement(t); own = {}
        diff = sorted(n for n in da.keys() | db.keys() if da.get(n) != db.get(n)); real, mark = [], []
        for n in diff:
            k = da.get(n, ("absent",))[0]; l = db.get(n, ("absent",))[0]; why = [k + " / " + l]
            if k == l and k not in ("inductive", "absent"):
                x, y = A.decl[A.byname[n]][1], B.decl[B.byname[n]][1]
                why = [z for q in ("type", "value") if q in x and (q == "type" or k != "thm") for z in A.differ(x[q], B, y[q], q)]
                if [A.name(i) for i in x["levelParams"]] != [B.name(i) for i in y["levelParams"]]: why.append("universe parameters")
            (mark if why and all(": binder kind of " in z for z in why) else real).append((n[1:], k, why))
        bad += (ra != rb) + len(real)
        for k, _ in da.values(): own[k] = own.get(k, 0) + 1
        print(t); print("  statement:", "same" if ra == rb else "DIFFERENT", ra.hex()[:16], rb.hex()[:16])
        print("  declarations it depends on:", len(da), "in the statement file's export,", len(db), "in the solution's;", len(real), "differ,", len(mark), "more only in implicit/explicit marking", own)
        for n, k, why in real[:20] + mark[:20]: print("   ", k, n, why[:4])
    print("RESULT", "same" if not bad else "DIFFERENT"); sys.exit(bool(bad))
