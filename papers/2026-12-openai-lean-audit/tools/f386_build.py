#!/usr/bin/env python3
"""Compile the import cone of chosen root modules with plain `lean`, in dependency order.

It handles three things a plain driver does not:
  1. several source trees (module-name prefix -> source root), so that a third-party package the
     cone imports is compiled from its own pinned, patched checkout;
  2. per-module compiler options taken from a JSON file that transcribes the upstream lakefile
     (package options, plus the extra options the lakefile gives to particular libraries);
  3. per-module wall time, CPU time and peak resident memory (from wait4), and no time limit.

It never calls Lake and never touches the network.  It is meant to run inside the sandbox
(f386_sandbox.sh: no network, real home hidden, sources and Mathlib read-only).

Usage:
  python3 -I f386_build.py --config cfg.json --roots A.B,C.D --out <libdir> --logs <logdir> \
      --lean-path dir1:dir2:... [--workers 26] [--threads 2]

cfg.json:
  {"trees": [{"prefixes": ["OAI", "ComparatorChallenges"], "src_root": "/src",
              "options": ["-DautoImplicit=false"]}, ...],
   "extra_options": [{"prefix": "OAI.NumberTheory.BSD.RADCOM", "options": ["-D...=false"]}]}

State: <logdir>/status.tsv (module, state, wall seconds, exit code, peak RSS kB, CPU seconds).
Re-running skips modules whose olean exists and whose recorded source hash and option string match.
"""
import argparse
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from import_dag import parse_header  # noqa: E402


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--roots", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--logs", required=True)
    ap.add_argument("--lean-path", required=True)
    ap.add_argument("--workers", type=int, default=26)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--lean", default="lean")
    a = ap.parse_args()
    cfg = json.load(open(a.config))
    trees = cfg["trees"]
    extra = cfg.get("extra_options", [])

    def tree_of(m):
        for t in trees:
            for p in t["prefixes"]:
                if m == p or m.startswith(p + "."):
                    return t
        return None

    def options_of(m):
        t = tree_of(m)
        opts = list(t["options"])
        for e in extra:
            p = e["prefix"]
            if m == p or m.startswith(p + "."):
                opts += e["options"]
        return opts

    deps = {}
    order = []
    stack = [r for r in a.roots.split(",") if r]
    seen = set(stack)
    while stack:
        m = stack.pop()
        t = tree_of(m)
        if t is None:
            raise SystemExit("root or import outside the configured trees: %s" % m)
        p = os.path.join(t["src_root"], *m.split(".")) + ".lean"
        with open(p, encoding="utf-8", errors="replace") as fh:
            imps, _ = parse_header(fh.read())
        deps[m] = sorted({x for x, _ in imps if tree_of(x) is not None})
        order.append(m)
        for x in deps[m]:
            if x not in seen:
                seen.add(x)
                stack.append(x)
    os.makedirs(a.out, exist_ok=True)
    os.makedirs(a.logs, exist_ok=True)
    env = dict(os.environ)
    # our own output directory FIRST: Lean resolves a module root in the first LEAN_PATH entry
    # that has a directory of that name.
    env["LEAN_PATH"] = os.path.abspath(a.out) + ":" + a.lean_path
    lock = threading.Lock()
    status = {}
    t_start = time.time()
    statf = open(os.path.join(a.logs, "status.tsv"), "a", encoding="utf-8")
    print("cone: %d modules; workers=%d threads=%d" % (len(order), a.workers, a.threads), flush=True)

    def record(m, state, secs, code, rss, cpu):
        with lock:
            status[m] = state
            statf.write("%s\t%s\t%.1f\t%s\t%d\t%.1f\n" % (m, state, secs, code, rss, cpu))
            statf.flush()
            done = len(status)
            if done % 200 == 0 or state == "FAILED":
                n_ok = sum(1 for s in status.values() if s in ("built", "reused"))
                print("[%6.0fs] %d/%d done (ok %d, failed-or-skipped %d) last=%s %s" % (
                    time.time() - t_start, done, len(order), n_ok, done - n_ok, m, state), flush=True)

    futures = {}
    gate = threading.Semaphore(a.workers)

    def build(m):
        for d in deps[m]:
            if futures[d].result() is False:
                record(m, "SKIPPED_dep_failed", 0, "-", 0, 0)
                return False
        t = tree_of(m)
        rel = os.path.join(*m.split(".")) + ".lean"
        src = os.path.join(t["src_root"], rel)
        olean = os.path.join(a.out, *m.split(".")) + ".olean"
        ilean = olean[:-6] + ".ilean"
        hfile = olean[:-6] + ".srchash"
        opts = options_of(m)
        h = sha(src) + " " + " ".join(opts)
        if os.path.exists(olean) and os.path.exists(hfile) and open(hfile).read().strip() == h:
            record(m, "reused", 0, 0, 0, 0)
            return True
        os.makedirs(os.path.dirname(olean), exist_ok=True)
        cmd = [a.lean, "-j%d" % a.threads] + opts + ["-o", olean, "-i", ilean, rel]
        logp = os.path.join(a.logs, "mod", m + ".log")
        os.makedirs(os.path.dirname(logp), exist_ok=True)
        with gate:
            t0 = time.time()
            with open(logp, "wb") as lf:
                p = subprocess.Popen(cmd, cwd=t["src_root"], env=env, stdout=lf, stderr=subprocess.STDOUT)
                _, st, ru = os.wait4(p.pid, 0)
            secs = time.time() - t0
        code = os.waitstatus_to_exitcode(st)
        p.returncode = code
        cpu = ru.ru_utime + ru.ru_stime
        if code == 0 and os.path.getsize(logp) == 0:
            os.remove(logp)
        else:
            with open(logp, "ab") as lf:
                lf.write(("\n$ %s\nexit=%d wall=%.1f cpu=%.1f maxrss_kb=%d\n" % (
                    " ".join(cmd), code, secs, cpu, ru.ru_maxrss)).encode())
        if code != 0:
            record(m, "FAILED", secs, code, ru.ru_maxrss, cpu)
            return False
        with open(hfile, "w") as fh:
            fh.write(h + "\n")
        record(m, "built", secs, 0, ru.ru_maxrss, cpu)
        return True

    # dependency waits must not occupy compile slots: one thread per module, compile slots by `gate`
    wait_pool = cf.ThreadPoolExecutor(max_workers=len(order) + 8)
    submitted = set()

    def submit(root):
        st = [(root, 0)]
        while st:
            m, i = st.pop()
            if m in submitted:
                continue
            ds = deps[m]
            if i < len(ds):
                st.append((m, i + 1))
                if ds[i] not in submitted:
                    st.append((ds[i], 0))
            else:
                submitted.add(m)
                futures[m] = wait_pool.submit(build, m)

    for r in a.roots.split(","):
        if r:
            submit(r)
    ok = True
    for m, f in futures.items():
        if f.result() is False:
            ok = False
    n_ok = sum(1 for s in status.values() if s in ("built", "reused"))
    print("FINISHED modules=%d ok=%d failed_or_skipped=%d wall=%.0fs" % (
        len(order), n_ok, len(order) - n_ok, time.time() - t_start), flush=True)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
