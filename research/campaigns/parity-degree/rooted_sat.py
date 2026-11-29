#!/usr/bin/env python3
"""Exact SAT test: does a (5,5,43)-graph exist with a vertex v whose
neighbourhood N(v) induces the given graph A (|A| = k)?

Vertices: A = 0..k-1 (edges fixed), W = k..41 (the 42-k non-neighbours of v),
v = 42 (adjacent to all of A, none of W).  Free variables: every pair with at
least one end in W.  Clauses (exact, no symmetry breaking):
  * every 5-set S of 0..41 meeting W is neither a clique nor independent
    (only emitted when S∩A is itself a clique / independent in A);
  * every 4-set of W is not independent (else it is independent with v).
5-sets through v and meeting A are automatically fine (v~A, v!~W), and 5-sets
of A∪{v} are fine because A is K4-free with alpha(A) <= 4.
"""
import itertools, sys, time, threading, json
from pysat.solvers import Cadical153

N = 42


def decode_g6(s):
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]:
        v = ord(ch) - 63; bits += [(v >> (5 - i)) & 1 for i in range(6)]
    adj = [set() for _ in range(n)]; k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]: adj[i].add(j); adj[j].add(i)
            k += 1
    return n, adj


def build(adj, N=N):
    k = len(adj); W = list(range(k, N)); var = {}
    def x(i, j):
        if i > j: i, j = j, i
        if (i, j) not in var: var[(i, j)] = len(var) + 1
        return var[(i, j)]
    for i in range(N):
        for j in range(i + 1, N):
            if j >= k: x(i, j)
    def is_clique(S): return all(b in adj[a] for a, b in itertools.combinations(S, 2))
    def is_indep(S): return all(b not in adj[a] for a, b in itertools.combinations(S, 2))
    cl = []
    Asub = {r: ([S for S in itertools.combinations(range(k), r) if is_clique(S)],
                [S for S in itertools.combinations(range(k), r) if is_indep(S)]) for r in range(5)}
    for t in range(1, 6):
        for T in itertools.combinations(W, t):
            cq, ind = Asub[5 - t]
            for S in cq:
                Z = S + T; cl.append([-x(a, b) for a, b in itertools.combinations(Z, 2) if b >= k])
            for S in ind:
                Z = S + T; cl.append([x(a, b) for a, b in itertools.combinations(Z, 2) if b >= k])
    for T in itertools.combinations(W, 4):
        cl.append([x(a, b) for a, b in itertools.combinations(T, 2)])
    return var, cl


def solve(cl, timeout):
    s = Cadical153(bootstrap_with=cl)
    t = threading.Timer(timeout, s.interrupt); t.start()
    r = s.solve_limited(expect_interrupt=True); t.cancel()
    m = s.get_model() if r else None; s.delete(); return r, m


if __name__ == "__main__":
    path, idxs, timeout = sys.argv[1], [int(a) for a in sys.argv[2].split(",")], float(sys.argv[3])
    lines = open(path).read().split()
    for i in idxs:
        n, adj = decode_g6(lines[i]); t0 = time.time()
        var, cl = build(adj); tb = time.time() - t0
        r, m = solve(cl, timeout)
        print(json.dumps({"index": i, "n": n, "edges": sum(map(len, adj)) // 2, "vars": len(var),
                          "clauses": len(cl), "build_s": round(tb, 1), "result": {True: "SAT", False: "UNSAT", None: "TIMEOUT"}[r],
                          "solve_s": round(time.time() - t0 - tb, 1)}), flush=True)
