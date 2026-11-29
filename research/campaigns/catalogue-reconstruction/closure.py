#!/usr/bin/env python3
"""Deletion-closure test of the known (5,5,42) family.

For every known H (656) and v: H' = H - v (41 vertices), de-duplicated by
nauty canonical form.  Enumerate ALL S with H'+x (5,5)-free (CaDiCaL, blocking
clauses), canonicalise each resulting 42-vertex graph, and test membership in
the known set.  Sanity: the true N(v) must be among the solutions.
If every re-extension is known, then any (5,5,42)-graph sharing a 41-vertex
induced subgraph with a known graph is itself known.
usage: closure.py [limit_distinct_41_graphs]
"""
import sys, json, pathlib, collections, time
from pysat.solvers import Cadical153
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from extend import load_known, ext_cnf, to_g6, canon  # noqa: E402


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    known = load_known()
    known_can = set(canon([to_g6(nb, 42) for _, nb in known]))
    # all deletions, canonicalised
    dels = []
    for name, nb in known:
        for v in range(42):
            keep = [x for x in range(42) if x != v]
            idx = {x: i for i, x in enumerate(keep)}
            adj = [{idx[y] for y in nb[x] if y != v} for x in keep]
            dels.append((name, v, adj, {idx[y] for y in nb[v]}))
    dcan = canon([to_g6(adj, 41) for _, _, adj, _ in dels])
    first = {}
    for d, c in zip(dels, dcan):
        first.setdefault(c, d)
    print(f"deletions: {len(dels)}, distinct 41-vertex deletion classes: {len(first)}", flush=True)
    stats = collections.Counter(); sols_hist = collections.Counter(); t0 = time.time()
    unknown_examples = []
    for k, (c, (name, v, adj, trueN)) in enumerate(first.items()):
        if limit and k >= limit:
            break
        vs, cl = ext_cnf(adj, range(41))
        s = Cadical153(bootstrap_with=cl)
        sols = []
        while s.solve():
            m = s.get_model()[:41]
            sols.append({vs[i] for i in range(41) if m[i] > 0})
            s.add_clause([-l for l in m])
        sols_hist[len(sols)] += 1
        stats["true N(v) found"] += trueN in sols
        g6s = []
        for S in sols:
            ad = [set(a) for a in adj] + [set(S)]
            for y in S:
                ad[y].add(41)
            g6s.append(to_g6(ad, 42))
        cs = canon(g6s)
        for S, cc in zip(sols, cs):
            stats["re-extensions"] += 1
            if cc in known_can:
                stats["re-extension known"] += 1
            else:
                stats["re-extension UNKNOWN"] += 1
                if len(unknown_examples) < 5:
                    unknown_examples.append({"from": name, "deleted": v, "S": sorted(S)})
        stats["classes done"] += 1
        if k % 500 == 0:
            print(k, dict(stats), f"{time.time()-t0:.0f}s", flush=True)
    out = {"distinct 41-vertex deletion classes": len(first), "stats": dict(stats),
           "solutions per class histogram": dict(sorted(sols_hist.items())),
           "unknown examples": unknown_examples}
    print(json.dumps(out, indent=1))
    pathlib.Path(__file__).with_name("closure_results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
