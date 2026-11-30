#!/usr/bin/env python3
"""Degree-24 rooted encodings for a hypothetical (5,5,43)-graph G with
d(v)=24 and G[N(v)] = A in R(4,5,24).  Vertices A=0..23, W=24..41, v=42.

E0 = rooted_sat.build (exact Ramsey clauses) + sb.add_sb (sound W-row order).
E1 = E0 + the following implied constraints, each proved in SPEC.md:
  S1  18 <= deg_G(u) <= 24 for every u != v         [R(4,5) <= 25, H1]
  S2  |N(w) ∩ A| >= |A|-17 (=7) for w in W                    [R(4,4) = 18]
  S3  |N(w) ∩ W| >= |W|-14 (=4) for w in W                    [R(3,5) = 14]
  S4  |N(a) ∩ N(b) ∩ W| <= 12 - |N_A(a) ∩ N_A(b)|   for edges ab of A  [R(3,5)]
  S5  |C(a,b)| <= 13 for non-edges ab of A, where
      C = common non-neighbourhood in A ∪ W          [R(3,5)]
Selection of S-constraints is by flag so that each can be measured."""
import sys, itertools, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import rooted_sat as r, sb
from pysat.card import CardEnc, EncType

K, N = 24, 42


def encode(adj, S=("S1", "S2", "S3", "S4", "S5"), N=N, mutate=0):
    """N = number of vertices other than v (42 for a 43-vertex graph)."""
    K = len(adj); dlo = (N + 1) - 25  # window [n-25, 24] for an n-vertex (5,5)-graph
    var, cl = r.build(adj, N=N)
    cl = sb.add_sb(var, cl, K, N)
    top = max(max(abs(l) for l in c) for c in cl)
    W = range(K, N)
    def x(i, j): return var[(min(i, j), max(i, j))]
    def card(lits, lb=None, ub=None, const=0):
        nonlocal top
        out = []
        if ub is not None:
            b = ub - const
            if b < 0: out.append([])
            elif b < len(lits):
                e = CardEnc.atmost(lits, bound=b, top_id=top, encoding=EncType.seqcounter); top = max(top, e.nv); out += e.clauses
        if lb is not None:
            b = lb - const
            if b > len(lits): out.append([])
            elif b > 0:
                e = CardEnc.atleast(lits, bound=b, top_id=top, encoding=EncType.seqcounter); top = max(top, e.nv); out += e.clauses
        return out
    extra = []
    if "S1" in S:
        for a in range(K):
            extra += card([x(a, w) for w in W], lb=dlo, ub=24, const=len(adj[a]) + 1)
        for w in W:
            extra += card([x(u, w) for u in range(N) if u != w], lb=dlo, ub=24)
    if "S2" in S:
        for w in W: extra += card([x(a, w) for a in range(K)], lb=K - 17)  # |A \ N(w)| <= R(4,4)-1
    if "S3" in S:
        for w in W: extra += card([x(u, w) for u in W if u != w], lb=(N - K - 1) - 13)  # |W \ N[w]| <= R(3,5)-1
    def andvar(p, q):
        nonlocal top
        top += 1; z = top; extra.extend([[-z, p], [-z, q], [z, -p, -q]]); return z
    def norvar(p, q):
        nonlocal top
        top += 1; z = top; extra.extend([[-z, -p], [-z, -q], [z, p, q]]); return z
    if "S4" in S or "S5" in S:
        for a, b in itertools.combinations(range(K), 2):
            if b in adj[a] and "S4" in S:
                c = len(adj[a] & adj[b])
                extra += card([andvar(x(a, w), x(b, w)) for w in W], ub=12 - mutate, const=c)
            if b not in adj[a] and "S5" in S:
                c = sum(1 for u in range(K) if u not in (a, b) and u not in adj[a] and u not in adj[b])
                extra += card([norvar(x(a, w), x(b, w)) for w in W], ub=13, const=c)
    return var, cl + extra, top


if __name__ == "__main__":
    from pysat.formula import CNF
    cat, i, mode, out = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
    n, adj = r.decode_g6(open(cat).read().split()[i])
    if mode == "E0":
        var, cl = r.build(adj, N=N); cl = sb.add_sb(var, cl, K, N)
    else:
        S = ("S1", "S2", "S3", "S4", "S5") if mode == "E1" else tuple(mode.split("+"))
        var, cl, _ = encode(adj, S)
    CNF(from_clauses=cl).to_file(out)
    print(mode, i, "edges", sum(map(len, adj)) // 2, "clauses", len(cl))
