#!/usr/bin/env python3
"""Soundness test of E1 one order lower (42-vertex graphs, N=41): for roots v of
known (5,5,42)-graphs, relabel so that N(v) = 0..d-1, W = d..40, v = 41, and
force H's own edge assignment as unit clauses.  E1 (with its S1-S5 constraints
instantiated for n = 42) must stay satisfiable, otherwise some added
constraint (or its encoding) would exclude a real Ramsey graph.  The W-row
symmetry break is order-dependent, so W is sorted by A-trace first (as the
soundness proof of sb.py does)."""
import sys, random, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rooted_sat as r, encode as E
from pysat.solvers import Cadical153
random.seed(2)
lines = open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split()
MUT = int(sys.argv[1]) if len(sys.argv) > 1 else 0
ok = tot = 0
for gi in random.sample(range(len(lines)), 10):
    n, adj = r.decode_g6(lines[gi])
    for v in random.sample(range(n), 2):
        nb = sorted(adj[v]); d = len(nb)
        non = sorted(set(range(n)) - adj[v] - {v}, key=lambda w: [int(a in adj[w]) for a in nb])
        order = nb + non + [v]; pos = {x: i for i, x in enumerate(order)}
        H = [set(pos[y] for y in adj[x]) for x in order]
        A = [H[i] & set(range(d)) for i in range(d)]
        var, cl, _ = E.encode(A, N=41, mutate=MUT)
        units = [[var[k] if k[1] in H[k[0]] else -var[k]] for k in var]
        s = Cadical153(bootstrap_with=cl + units); ok += s.solve(); tot += 1; s.delete()
print(json.dumps({"mutation_S4_bound_minus": MUT, "roots_tested": tot, "E1_satisfied_by_true_graph": ok}))
