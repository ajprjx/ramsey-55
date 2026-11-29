#!/usr/bin/env python3
"""Phase 0 validation + Phase 1 one-vertex extensions of the known (5,5,42) graphs.

A new vertex x with N(x)=S extends H to a (5,5)-free graph iff
   H[S] has no K4            (else K4 + x = K5)
   H[V-S] has no independent 4-set  (else it + x = I5)
(H itself is (5,5)-free).  CNF over s_i = [i in S]:
   each K4 Q:      OR_{i in Q} -s_i
   each indep. 4-set I: OR_{i in I} s_i
UNSAT => H has no admissible extension.  Each UNSAT is certified by a DRAT
proof from CaDiCaL, checked by drat-trim (independent checker); cross-checked
with a second solver (Glucose 4).
usage: extend.py [--proofs DIR]
"""
import sys, os, json, itertools, subprocess, pathlib
from pysat.solvers import Cadical153, Glucose4
sys.path.insert(0, "/tmp/ramsey55repo/research/harness")
import g6  # noqa: E402

DRAT = "/private/tmp/claude-501/-Users-alistairjoseph/ab0fc189-f886-4d25-9124-083519cada44/scratchpad/drat-trim/drat-trim"


def load_known():
    lines = [l for l in open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split() if l]
    out = []
    for i, l in enumerate(lines):
        n, nb = g6.decode_g6(l); nb = [set(x) for x in nb]
        out.append((f"H{i}", nb))
        out.append((f"H{i}c", [set(range(n)) - nb[v] - {v} for v in range(n)]))
    return out


def cliques4(nb, verts):
    vs = sorted(verts); vset = set(vs); res = []
    for a in vs:
        Na = [b for b in nb[a] if b > a and b in vset]
        for b in Na:
            Nab = [c for c in Na if c > b and c in nb[b]]
            for c in Nab:
                for d in Nab:
                    if d > c and d in nb[c]:
                        res.append((a, b, c, d))
    return res


def ext_cnf(nb, verts):
    """CNF (1-based vars over sorted verts) for admissible extensions of H[verts]."""
    vs = sorted(verts); idx = {v: i + 1 for i, v in enumerate(vs)}
    co = {v: set(vs) - nb[v] - {v} for v in vs}
    cl = [[-idx[x] for x in Q] for Q in cliques4(nb, vs)]
    cl += [[idx[x] for x in I] for I in cliques4(co, vs)]
    return vs, cl


def to_g6(adj, n):
    import networkx as nx
    G = nx.Graph(); G.add_nodes_from(range(n))
    G.add_edges_from((a, b) for a in range(n) for b in adj[a] if a < b)
    return nx.to_graph6_bytes(G, header=False)


def canon(g6bytes_list):
    out = subprocess.run(["labelg", "-q"], input=b"".join(g6bytes_list),
                         capture_output=True, check=True).stdout
    return out.decode().split()


def main():
    proofs = None
    if "--proofs" in sys.argv:
        proofs = pathlib.Path(sys.argv[sys.argv.index("--proofs") + 1]); proofs.mkdir(parents=True, exist_ok=True)
    known = load_known()
    # Phase 0
    bad = [name for name, nb in known if not g6.is_r55_free(42, [frozenset(x) for x in nb])]
    cans = canon([to_g6(nb, 42) for _, nb in known])
    rep = {"graphs (328 + complements)": len(known), "not (5,5)-free": len(bad),
           "distinct canonical forms": len(set(cans))}
    print("Phase 0:", rep, flush=True)
    # Phase 1
    sat = 0; drat_ok = 0; glu_agree = 0; ncl = []
    for (name, nb) in known:
        vs, cl = ext_cnf(nb, range(42)); ncl.append(len(cl))
        s = Cadical153(bootstrap_with=cl, with_proof=proofs is not None)
        r = s.solve()
        g = Glucose4(bootstrap_with=cl); glu_agree += (g.solve() == r)
        if r:
            sat += 1; print("ADMISSIBLE EXTENSION FOUND for", name, s.get_model()); continue
        if proofs is not None:
            cnf = proofs / f"{name}.cnf"; prf = proofs / f"{name}.drat"
            cnf.write_text(f"p cnf 42 {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl))
            prf.write_text("\n".join(s.get_proof()) + "\n")
            out = subprocess.run([DRAT, str(cnf), str(prf)], capture_output=True, text=True).stdout
            drat_ok += "s VERIFIED" in out
    rep1 = {"graphs with an admissible 1-vertex extension": sat,
            "UNSAT certified by drat-trim": drat_ok if proofs else "not requested",
            "Glucose agrees with CaDiCaL": glu_agree,
            "clauses per CNF min/max": [min(ncl), max(ncl)]}
    print("Phase 1:", rep1)
    pathlib.Path(__file__).with_name("phase01_results.json").write_text(json.dumps({"phase0": rep, "phase1": rep1}, indent=1))


if __name__ == "__main__":
    main()
