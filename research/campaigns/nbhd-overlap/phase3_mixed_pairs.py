#!/usr/bin/env python3
"""Phase 3: elimination rate of admissible-but-non-real neighbourhood pairs.

Side 1 = real pointed neighbourhood (G_i[N(u)], v) and side 2 = real pointed
neighbourhood (G_j[N(v')], u') from a DIFFERENT catalogue graph (or complement),
both with codegree 13 (so both overlaps are the unique (3,5,13)-graph).
For every isomorphism phi: C_j -> C_i, glue into W = {u,v} u A u C u B with
A-B pairs free, and ask SAT whether some completion has no K5 / no I5.
The pair is compatible iff some phi is SAT.  Control: same graph, same edge.
"""
import sys, json, random, itertools, pathlib
import networkx as nx
from networkx.algorithms.isomorphism import GraphMatcher
from pysat.solvers import Cadical153
sys.path.insert(0, "/tmp/ramsey55repo/research/harness")
import g6  # noqa: E402


def load():
    lines = [l for l in open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split() if l]
    gs = []
    for l in lines:
        n, nb = g6.decode_g6(l); nb = [set(x) for x in nb]
        gs.append(nb); gs.append([set(range(n)) - nb[x] - {x} for x in range(n)])
    return gs


def side(G, x, p):
    """Pointed neighbourhood of x pointed at neighbour p: returns (A, C, adjacency on N(x))."""
    C = sorted(G[x] & G[p]); A = sorted(G[x] - G[p] - {p})
    return A, C


def glue_sat(G1, u, v, G2, v2, u2, phi):
    # side 1: N_G1(u) pointed at v ; side 2: N_G2(v2) pointed at u2 ; phi: C2 -> C1
    A = [("A", a) for a in sorted(G1[u] - G1[v] - {v})]
    C = [("C", c) for c in sorted(G1[u] & G1[v])]
    B = [("B", b) for b in sorted(G2[v2] - G2[u2] - {u2})]
    W = [("u", u), ("v", v)] + A + C + B
    inv = {c1: c2 for c2, c1 in phi.items()}

    def adj(x, y):
        tx, ty = x[0], y[0]
        if {tx, ty} == {"u", "v"}:
            return True
        if "u" in (tx, ty):
            o = y if tx == "u" else x
            return o[0] in ("A", "C")
        if "v" in (tx, ty):
            o = y if tx == "v" else x
            return o[0] in ("B", "C")
        if tx in ("A", "C") and ty in ("A", "C"):
            return y[1] in G1[x[1]]
        if tx in ("B", "C") and ty in ("B", "C"):
            a = x[1] if tx == "B" else inv[x[1]]
            b = y[1] if ty == "B" else inv[y[1]]
            return b in G2[a]
        return None  # A-B: free
    var = {}
    for a in A:
        for b in B:
            var[(a, b)] = var[(b, a)] = len(var) // 2 + 1
    Aset, Bset = set(A), set(B)
    cls = []
    for S in itertools.combinations(W, 5):
        if not (Aset.intersection(S) and Bset.intersection(S)):
            continue
        free = []; cc = True; ci = True
        for x, y in itertools.combinations(S, 2):
            if (x, y) in var:
                free.append(var[(x, y)])
            else:
                e = adj(x, y)
                if e:
                    ci = False
                else:
                    cc = False
            if not cc and not ci:
                break
        if cc:
            cls.append([-f for f in free])
        if ci:
            cls.append(list(free))
    s = Cadical153(bootstrap_with=cls)
    return s.solve()


def isos(G1, C1, G2, C2):
    H1 = nx.Graph(); H1.add_nodes_from(C1)
    H1.add_edges_from((a, b) for a, b in itertools.combinations(C1, 2) if b in G1[a])
    H2 = nx.Graph(); H2.add_nodes_from(C2)
    H2.add_edges_from((a, b) for a, b in itertools.combinations(C2, 2) if b in G2[a])
    return [dict(m) for m in GraphMatcher(H2, H1).isomorphisms_iter()]  # C2 -> C1


def main():
    npairs = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    gs = load(); rng = random.Random(7)
    edges13 = [(gi, u, v) for gi, G in enumerate(gs) for u in range(42) for v in G[u]
               if len(G[u] & G[v]) == 13]
    out = {"mixed": [], "control": []}
    for _ in range(npairs):
        (i, u, v), (j, u2, v2) = rng.sample(edges13, 2)
        if i // 2 == j // 2:
            continue
        G1, G2 = gs[i], gs[j]
        maps = isos(G1, sorted(G1[u] & G1[v]), G2, sorted(G2[v2] & G2[u2]))
        sat_maps = sum(1 for phi in maps if glue_sat(G1, u, v, G2, v2, u2, phi))
        out["mixed"].append({"g1": i, "g2": j, "isomorphisms": len(maps), "SAT gluings": sat_maps})
        print("mixed", i, j, "isos", len(maps), "SAT", sat_maps, flush=True)
    for _ in range(5):
        i, u, v = rng.choice(edges13); G = gs[i]
        C = sorted(G[u] & G[v]); phi = {c: c for c in C}
        out["control"].append({"g": i, "SAT (identity gluing)": glue_sat(G, u, v, G, v, u, phi)})
    comp = sum(1 for r in out["mixed"] if r["SAT gluings"] > 0)
    print(f"mixed pairs: {len(out['mixed'])}, compatible (some phi SAT): {comp}; "
          f"controls SAT: {sum(r['SAT (identity gluing)'] for r in out['control'])}/5")
    fr = [r["SAT gluings"] / r["isomorphisms"] for r in out["mixed"]]
    print(f"fraction of (pair, phi) gluings that are SAT: {sum(fr)/len(fr):.3f}")
    pathlib.Path(__file__).with_name("phase3_mixed_results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
