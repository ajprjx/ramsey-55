#!/usr/bin/env python3
"""Exact diagnostic check of McKay-Radziszowski's Conjecture 1 (1997),
proven by Engstrom (2010, arXiv:1002.4304). Uses networkx only for graph
representation/enumeration (graph_atlas, gnp_random_graph) -- all
induced-subgraph counts s(J,X) below are computed by independent,
from-scratch brute-force combinatorics, not by networkx's own
clique/isomorphism routines, so this is a genuine second check of the
hand-transcribed p1/p2/p3 formulas, not a restatement of them.

Usage:
    python3 research/campaigns/mr-conjecture-1/check_conjecture1.py
"""
import itertools
import random
import sys
import pathlib

import networkx as nx


# ---- exact induced-subgraph counts, from scratch ---------------------

def s_K1(adj, verts):
    return len(verts)


def counts(adj, verts):
    """Single combined pass: classifies every 2-, 3- and 4-subset exactly
    once by (edge count, degree sequence) -- the unique signature for each
    of the 4-vertex motifs on an unlabeled 4-set -- rather than re-scanning
    4-subsets once per motif (needed for n up to ~22 on the real catalogue)."""
    verts = list(verts)
    c = dict(K1=len(verts), K2=0, K3=0, C4=0, K13=0, P4=0, P3=0, T31=0, T32=0)

    for a, b in itertools.combinations(verts, 2):
        if b in adj[a]:
            c['K2'] += 1

    for a, b, d in itertools.combinations(verts, 3):
        e = (b in adj[a]) + (d in adj[a]) + (d in adj[b])
        if e == 3:
            c['K3'] += 1
        elif e == 2:
            c['P3'] += 1
        # e==0 (empty) or e==1 (single edge + isolated) are disconnected, not counted anywhere

    for quad in itertools.combinations(verts, 4):
        edges = [(x, y) for x, y in itertools.combinations(quad, 2) if y in adj[x]]
        ne = len(edges)
        if ne not in (3, 4, 5):
            continue  # 0,1,2,6-edge quads are not among K13/P4/T31/T32/C4
        deg = {v: 0 for v in quad}
        for x, y in edges:
            deg[x] += 1
            deg[y] += 1
        degs = tuple(sorted(deg.values()))
        if ne == 3 and degs == (1, 1, 1, 3):
            c['K13'] += 1
        elif ne == 3 and degs == (1, 1, 2, 2):
            c['P4'] += 1
        elif ne == 4 and degs == (2, 2, 2, 2):
            c['C4'] += 1
        elif ne == 4 and degs == (1, 2, 2, 3):
            c['T31'] += 1
        elif ne == 5:
            c['T32'] += 1
        # ne==3, degs==(0,2,2,2) is a triangle+isolated vertex -- disconnected, not counted
    return c


def p1(n, s):
    K1, K2, K3, C4, K13, P4, T31, T32, P3 = (
        s['K1'], s['K2'], s['K3'], s['C4'], s['K13'], s['P4'], s['T31'], s['T32'], s['P3'])
    return (n*(n-3)*K1 - (n**2+2*n-6)*K1**2 + 3*n*K1**3 - 2*K1**4
            + 2*(n**2+n-8)*K2 - 12*K2**2
            - 12*(n-1)*K1*K2 + 12*K1**2*K2
            + 72*C4
            + 12*(n-2)*K3 + 24*K13
            + 24*P4 + 24*T31
            + 12*(n+2)*P3 - 24*K1*P3 + 32*T32)


def p2(n, s):
    K2, K13, C4, T31, T32, P3 = s['K2'], s['K13'], s['C4'], s['T31'], s['T32'], s['P3']
    return 4*K2**2 - 12*K13 - 8*C4 - 8*T31 - 24*T32 + 2*(n-8)*P3


def p3(n, sx, sy):
    K1x, P3y, K2y = sx['K1'], sy['P3'], sy['K2']
    return 4*K1x*P3y - 2*(n-2)*K1x*K2y + 4*K1x**2*K2y


def check_graph(G):
    n = G.number_of_nodes()
    adj = {v: set(G.neighbors(v)) for v in G.nodes()}
    total = 0
    for v in G.nodes():
        Xp = adj[v]                                   # G_v^+ : neighbors of v
        Xm = set(G.nodes()) - adj[v] - {v}             # G_v^- : non-neighbors of v, excl. v
        sx = counts(adj, Xp)
        sy = counts(adj, Xm)
        total += p1(n, sx) + p2(n, sy) + p3(n, sx, sy)
    return total


def run():
    results = {"exhaustive_small": [], "random": [], "catalogue": []}

    # --- exhaustive: all graphs on <=7 vertices, one per isomorphism class ---
    print("Exhaustive check: all non-isomorphic graphs on <=7 vertices (networkx graph_atlas)...")
    atlas = nx.graph_atlas_g()  # all graphs up to 7 vertices, 1253 total
    n_checked = 0
    n_violations = 0
    for G in atlas:
        if G.number_of_nodes() == 0:
            continue
        val = check_graph(G)
        n_checked += 1
        if val != 0:
            n_violations += 1
            results["exhaustive_small"].append(
                {"n": G.number_of_nodes(), "edges": sorted(G.edges()), "value": val})
    print(f"  checked {n_checked} graphs (atlas, <=7 vertices), violations: {n_violations}")

    # --- random graphs of varied density, several sizes ---
    print("Random graphs of varied density...")
    random.seed(20261128)
    n_checked = 0
    n_violations = 0
    for n in (10, 15, 20, 30):
        for p in (0.1, 0.3, 0.5, 0.7, 0.9):
            for trial in range(3):
                G = nx.gnp_random_graph(n, p, seed=random.randint(0, 10**9))
                val = check_graph(G)
                n_checked += 1
                if val != 0:
                    n_violations += 1
                    results["random"].append({"n": n, "p": p, "trial": trial, "value": val})
    print(f"  checked {n_checked} random graphs, violations: {n_violations}")

    # --- the actual 42-vertex McKay catalogue, plus complements (distinct check: p1 != p2) ---
    print("McKay 42-vertex catalogue (328 graphs) and their complements...")
    cat_path = pathlib.Path(__file__).parent.parent.parent / "data" / "r55_42some.g6"
    graphs = list(nx.read_graph6(str(cat_path)))
    n_checked = 0
    n_violations = 0
    for idx, G in enumerate(graphs):
        for tag, H in (("orig", G), ("complement", nx.complement(G))):
            val = check_graph(H)
            n_checked += 1
            if val != 0:
                n_violations += 1
                results["catalogue"].append({"index": idx, "tag": tag, "value": val})
    print(f"  checked {n_checked} catalogue graphs (328 + 328 complements), violations: {n_violations}")

    total_violations = sum(len(v) for v in results.values())
    print(f"\nTOTAL VIOLATIONS: {total_violations}")
    return results, total_violations


if __name__ == "__main__":
    results, total_violations = run()
    sys.exit(1 if total_violations else 0)
