#!/usr/bin/env python3
"""Exact graph6 decoder + Ramsey witness checker.

Decodes ramsey-5-5-lower-43.g6 (42 vertices, 428 edges — Geoffrey Exoo's 1989
witness graph) and certifies: no 5-clique, no independent set of size 5 =>
R(5,5) >= 43.

Decoder follows the graph6 spec as implemented by networkx: upper triangle
column-by-column, 6 bits per char, MSB first. This script is self-contained
(no networkx dependency) so it can be checked independently of the Lean proof
and of the Python script used to generate the Lean source.
"""
import itertools, sys

def decode_g6(path):
    raw = open(path, "rb").read().strip()
    if raw.startswith(b">>graph6<<"):
        raw = raw[10:]
    data = [c - 63 for c in raw]
    n = data[0]
    assert 0 <= n < 63, "only small-header graphs supported"
    data = data[1:]
    bits = []
    for d in data:
        bits += [(d >> i) & 1 for i in (5, 4, 3, 2, 1, 0)]
    need = n * (n - 1) // 2
    assert len(bits) >= need
    adj = [[0] * n for _ in range(n)]
    k = 0
    for j in range(1, n):          # column-major upper triangle
        for i in range(j):
            adj[i][j] = adj[j][i] = bits[k]
            k += 1
    return n, adj

def has_kclique(adj, n, k):
    for comb in itertools.combinations(range(n), k):
        if all(adj[a][b] for a, b in itertools.combinations(comb, 2)):
            return comb
    return None

def main():
    n, adj = decode_g6(sys.argv[1] if len(sys.argv) > 1 else "ramsey-5-5-lower-43.g6")
    deg = [sum(r) for r in adj]
    print(f"n={n} edges={sum(deg)//2} degrees={sorted(set(deg))}")
    c5 = has_kclique(adj, n, 5)
    comp = [[1 - adj[i][j] if i != j else 0 for j in range(n)] for i in range(n)]
    i5 = has_kclique(comp, n, 5)
    print("5-clique:", c5)
    print("independent 5:", i5)
    if c5 is None and i5 is None:
        print(f"VERDICT: R(5,5) >= {n+1} certified (graph on {n} vertices, "
              f"clique-free 5 and indep-free 5)")
    else:
        print("VERDICT: WITNESS FAILS")
        sys.exit(1)

if __name__ == "__main__":
    main()
