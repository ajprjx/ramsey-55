#!/usr/bin/env python3
"""Sample first-level cubes of one degree-24 rooted instance and time them.
Cube = fix the A-trace of w=24 (the lex-first W vertex under the sound W-row
order of sb.py) to an admissible trace T from traces.c.  The cubes cover every
solution of E0+SB, so instance cost = sum of cube costs; we estimate it as
N_cubes x (sample mean), counting undecided cubes at the limit (lower bound).
UNSAT cubes are re-run with a DRAT proof checked by drat-trim; SAT cubes are
decoded and brute-force checked for K5 / independent 5-sets.
Usage: cube_sample.py CAT INDEX TRACES NSAMPLE LIMIT PAR OUT.jsonl"""
import sys, os, json, random, subprocess, pathlib, itertools, time, hashlib
HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "extreme-degree"))
import rooted_sat as r, sb
SP = pathlib.Path("/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad/cubes")
DRAT = "/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad/drat-trim/drat-trim"
cat, idx, trp, ns, lim, par, outp = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
lines = open(cat).read().split(); assert len(lines) == 352366
n, adj = r.decode_g6(lines[idx]); var, cl = r.build(adj); cl = sb.add_sb(var, cl, 24)
nv = max(abs(l) for c in cl for l in c); body = "".join(" ".join(map(str, c)) + " 0\n" for c in cl)
traces = [int(x) for x in open(trp).read().split()]
def write(path, units):
    with open(path, "w") as f:
        f.write(f"p cnf {nv} {len(cl) + len(units)}\n"); f.write(body)
        f.write("".join(f"{u} 0\n" for u in units))
def run(cnf, proof=None):
    args = ["kissat", f"--time={lim}", "-q", str(cnf)] + ([str(proof)] if proof else [])
    p = subprocess.Popen(args, stdout=subprocess.PIPE, text=True); return p
def finish(p):
    out = p.stdout.read(); _, status, ru = os.wait4(p.pid, 0); p.returncode = status
    res = "SAT" if "s SATISFIABLE" in out else "UNSAT" if "s UNSATISFIABLE" in out else "UNKNOWN"
    return res, round(ru.ru_utime + ru.ru_stime, 2), out
def cube_units(T): return [var[(a, 24)] if T >> a & 1 else -var[(a, 24)] for a in range(24)]
def check_sat(out):
    lits = set(int(x) for l in out.splitlines() if l.startswith("v ") for x in l[2:].split())
    G = [set() for _ in range(43)]
    for a in range(24):
        for b in adj[a]: G[a].add(b)
        G[a].add(42); G[42].add(a)
    for (i, j), x in var.items():
        if x in lits: G[i].add(j); G[j].add(i)
    for S in itertools.combinations(range(43), 5):
        e = sum(1 for a, b in itertools.combinations(S, 2) if b in G[a])
        if e in (0, 10): return False
    return True
# parse baseline: base CNF + contradictory units
base = SP / f"base_{idx}.cnf"; write(base, [1, -1]); res0, t0, _ = finish(run(base))
random.seed(0); sample = random.sample(traces, ns); recs = []
for k in range(0, ns, par):
    batch = []
    for T in sample[k:k + par]:
        f = SP / f"c_{idx}_{T}.cnf"; write(f, cube_units(T)); batch.append((T, f, run(f)))
    for T, f, p in batch:
        res, t, out = finish(p); rec = {"index": idx, "cube": T, "trace_size": bin(T).count("1"), "result": res, "cpu_s": t}
        if res == "SAT": rec["sat_checked_r55_free"] = check_sat(out)
        if res == "UNSAT":
            pr = SP / f"c_{idx}_{T}.drat"; res2, _, _ = finish(run(f, pr))
            d = subprocess.run([DRAT, str(f), str(pr), "-t", "3000"], capture_output=True, text=True).stdout
            rec["drat_verified"] = (res2 == "UNSAT" and "s VERIFIED" in d); pr.unlink(missing_ok=True)
        recs.append(rec); f.unlink(missing_ok=True)
        with open(outp, "a") as fo: fo.write(json.dumps(rec) + "\n")
        print(json.dumps(rec), flush=True)
times = [x["cpu_s"] if x["result"] != "UNKNOWN" else lim for x in recs]
mean = sum(times) / len(times); und = sum(x["result"] == "UNKNOWN" for x in recs)
summ = {"index": idx, "edges": sum(map(len, adj)) // 2, "n_cubes": len(traces), "sampled": ns, "limit_s": lim,
        "parse_baseline_cpu_s": t0, "undecided": und, "unsat": sum(x["result"] == "UNSAT" for x in recs),
        "sat": sum(x["result"] == "SAT" for x in recs), "mean_cube_cpu_s_censored": round(mean, 2),
        "estimated_instance_cpu_days_lower": round(len(traces) * mean / 86400, 1)}
with open(outp, "a") as fo: fo.write(json.dumps({"summary": summ}) + "\n")
print(json.dumps({"summary": summ})); base.unlink(missing_ok=True)
