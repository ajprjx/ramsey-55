#!/usr/bin/env python3
"""Independent cross-check of closure.py's enumerations.

For each distinct 41-vertex deletion class: enumerate all admissible
extension sets S with Glucose 4 (independent of CaDiCaL) and compare the solution
count with CaDiCaL's.  With --drat N, also certify (for the first N classes) that
the enumeration is complete: the CNF plus all blocking clauses is UNSAT, with a
CaDiCaL DRAT proof checked by drat-trim.
"""
import sys, json, pathlib, subprocess, time
from pysat.solvers import Cadical153, Glucose4
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from extend import load_known, ext_cnf, to_g6, canon, DRAT  # noqa: E402


def enum(Solver, cl, k):
    s = Solver(bootstrap_with=cl); sols = []
    while s.solve():
        m = s.get_model()[:k]; sols.append(frozenset(i for i in range(k) if m[i] > 0))
        s.add_clause([-l for l in m])
    return sols


def main():
    ndrat = int(sys.argv[sys.argv.index("--drat") + 1]) if "--drat" in sys.argv else 0
    tmp = pathlib.Path("/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad/proofs41")
    tmp.mkdir(exist_ok=True)
    known = load_known(); dels = []
    for name, nb in known:
        for v in range(42):
            keep = [x for x in range(42) if x != v]; idx = {x: i for i, x in enumerate(keep)}
            dels.append([{idx[y] for y in nb[x] if y != v} for x in keep])
    cans = canon([to_g6(a, 41) for a in dels]); first = {}
    for a, c in zip(dels, cans):
        first.setdefault(c, a)
    agree = 0; drat_ok = 0; t0 = time.time()
    for k, adj in enumerate(first.values()):
        vs, cl = ext_cnf(adj, range(41))
        A = set(enum(Cadical153, cl, 41)); B = set(enum(Glucose4, cl, 41))
        agree += (A == B)
        if k < ndrat:
            full = cl + [[-(i + 1) if i in S else (i + 1) for i in range(41)] for S in A]
            s = Cadical153(bootstrap_with=full, with_proof=True); assert not s.solve()
            (tmp / "f.cnf").write_text(f"p cnf 41 {len(full)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in full))
            (tmp / "f.drat").write_text("\n".join(s.get_proof()) + "\n")
            out = subprocess.run([DRAT, str(tmp / "f.cnf"), str(tmp / "f.drat")], capture_output=True, text=True).stdout
            drat_ok += "s VERIFIED" in out
    out = {"classes": len(first), "CaDiCaL and Glucose solution sets identical": agree,
           "enumeration-completeness DRAT-verified": f"{drat_ok}/{min(ndrat, len(first))}",
           "seconds": round(time.time() - t0)}
    print(json.dumps(out, indent=1))
    pathlib.Path(__file__).with_name("closure_crosscheck_results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
