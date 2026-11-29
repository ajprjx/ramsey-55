#!/usr/bin/env python3
"""Validate rooted_sat.build on known graphs (one vertex fewer: N=41, i.e. 42-vertex
graphs).  For known (5,5,42)-graphs H and roots v: relabel so N(v)=0..d-1,
non-neighbours d..40, v=41.  (1) H's own assignment satisfies every clause
(soundness: no Ramsey graph is excluded).  (2) Random single/double flips of H:
the flipped assignment satisfies the clauses iff the flipped graph is
(5,5)-free (exactness), checked against an independent brute-force test."""
import sys, random, itertools, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rooted_sat as r

def r55free(adj, n):
    for S in itertools.combinations(range(n), 5):
        e = sum(1 for a, b in itertools.combinations(S, 2) if b in adj[a])
        if e in (0, 10): return False
    return True

def r55free_fast(adj, n):  # clique/indep search by extension
    def k5(adjf):
        for a in range(n):
            for b in adjf[a]:
                if b <= a: continue
                C = adjf[a] & adjf[b]
                for c in C:
                    if c <= b: continue
                    D = C & adjf[c]
                    for d in D:
                        if d <= c: continue
                        if any(e > d for e in D & adjf[d]): return True
        return False
    comp = [set(range(n)) - adj[i] - {i} for i in range(n)]
    return not k5(adj) and not k5(comp)

random.seed(1)
lines = open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split()
stats = {"roots": 0, "own_assignment_ok": 0, "flips": 0, "flip_agree": 0, "flips_creating_K5_or_I5": 0}
for gi in random.sample(range(len(lines)), 6):
    n, adj = r.decode_g6(lines[gi])
    for v in random.sample(range(n), 2):
        nb = sorted(adj[v]); non = sorted(set(range(n)) - adj[v] - {v})
        order = nb + non + [v]; pos = {x: i for i, x in enumerate(order)}
        H = [set(pos[y] for y in adj[x]) for x in order]
        d = len(nb); A = [H[i] & set(range(d)) for i in range(d)]
        var, cl = r.build(A, N=41)
        def sat(G):
            val = {k: (k[1] in G[k[0]]) for k in var}
            lit = lambda l: val[inv[abs(l)]] == (l > 0)
            return all(any(lit(l) for l in c) for c in cl)
        inv = {i: k for k, i in var.items()}
        stats["roots"] += 1; stats["own_assignment_ok"] += sat(H)
        for _ in range(30):
            G = [set(s) for s in H]
            for (a, b) in random.sample(list(var), random.choice([1, 2])):
                if b in G[a]: G[a].discard(b); G[b].discard(a)
                else: G[a].add(b); G[b].add(a)
            f = r55free_fast(G, 42); stats["flips"] += 1; stats["flip_agree"] += (sat(G) == f); stats["flips_creating_K5_or_I5"] += (not f)
print(json.dumps(stats))
