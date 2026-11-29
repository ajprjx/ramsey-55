#!/usr/bin/env python3
"""Rooted (5,5) blow-up SDP: add linear equality constraints, solve, certify.

Model (vertex colours: 2 = marked = the root's blob, 1 = other; edge colours:
1 red, 2 blue, 3 same-blob).  Linear constraints added as nonnegative
multipliers lambda_k on valid density inequalities g_k >= 0:
    p(marked vertex)   = 1/N     (root blob mass)
    p(same-blob pair)  = 1/N     (balanced blow-up of an N-vertex graph)
Objective (from flag.cpp, -lb): p(marked-unmarked blue pair) = 2*(1/N)*(nonDeg/N).

usage: rooted.py n N csdp_binary [den]
"""
import sys, subprocess, itertools
from fractions import Fraction as F
from math import comb
import numpy as np

sys.path.insert(0, __file__.rsplit('/', 1)[0])
from roundcert import read_X, round_psd  # noqa: E402


def load_graphs(fn, n):
    gs = []
    for line in open(fn):
        p = line.split()
        if not p or int(p[0]) != n:
            continue
        vc = [int(x) for x in p[2:2 + n]]
        ec = [int(x) for x in p[2 + n:2 + n + comb(n, 2)]]
        gs.append((vc, ec))
    return gs


def dens(vc, ec, n):
    pairs = list(itertools.combinations(range(n), 2))
    marked = F(sum(1 for c in vc if c == 2), n)
    blob = F(sum(1 for c in ec if c == 3), comb(n, 2))
    obj = F(sum(1 for (x, y), c in zip(pairs, ec) if c == 2 and vc[x] != vc[y]), comb(n, 2))
    return marked, blob, obj


def main():
    n, N, csdp = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    den = int(sys.argv[4]) if len(sys.argv) > 4 else 10**8
    pre = "F_vertices2_edges3"
    base = f"SDP_n{n}_LB_{pre}__objective.txt.dat-s"
    lines = open(base).read().split('\n')
    m = int(lines[0]); nb = int(lines[1]); sizes = [int(x) for x in lines[2].split()]
    c = [float(x) for x in lines[3].split()][:m]
    gs = load_graphs(f"{pre}__n{n}_unlabeled.txt", n)
    assert len(gs) == m, (len(gs), m)
    D = [dens(vc, ec, n) for vc, ec in gs]
    mism = sum(1 for i in range(m) if abs(float(D[i][2]) - c[i]) > 1e-12)
    print(f"m={m} graphs; objective-vs-graph mapping mismatches: {mism}")
    assert mism == 0
    g = [[d[0] - F(1, N), F(1, N) - d[1]] for d in D]
    K = 2
    out = [str(m), str(nb + 1), lines[2].strip() + f" -{K}", lines[3]] + [l for l in lines[4:] if l.strip()]
    for i in range(m):
        for k in range(K):
            if g[i][k] != 0:
                out.append(f"{i+1} {nb+1} {k+1} {k+1} {float(g[i][k])!r}")
    ext = f"ext_n{n}_N{N}.dat-s"
    open(ext, 'w').write('\n'.join(out) + '\n')
    res = ext + ".result"
    r = subprocess.run([csdp, ext, res], capture_output=True, text=True)
    tail = [l for l in r.stdout.split('\n') if 'objective' in l or 'Success' in l or 'Failure' in l]
    print('\n'.join(tail))
    # exact certificate
    sizes2 = sizes + [-K]
    X = read_X(res, sizes2)
    lam = [0.0] * K
    f = open(res); f.readline()
    for line in f:
        p = line.split()
        if len(p) == 5 and p[0] == '2' and int(p[1]) == nb + 1:
            lam[int(p[2]) - 1] = float(p[4])
    lamr = [max(F(0), F(round(x * den), den)) for x in lam]
    Xr = {b: round_psd(M, den) for b, M in X.items()}
    A = {}
    for l in lines[4:]:
        p = l.split()
        if len(p) != 5 or p[0] == '0' or sizes[int(p[1]) - 1] < 0:
            continue
        A.setdefault(int(p[0]), []).append((int(p[1]), int(p[2]) - 1, int(p[3]) - 1, int(float(p[4]))))
    D3 = den ** 3
    best = None
    for i in range(1, m + 1):
        s = 0
        for b, r_, c_, v in A.get(i, []):
            s += v * Xr[b][r_][c_] * (1 if r_ == c_ else 2)
        val = D[i - 1][2] - F(s, D3) - sum(lamr[k] * g[i - 1][k] for k in range(K))
        if best is None or val < best:
            best = val
    nondeg = best * N * N / 2
    print(f"exact: p(marked-unmarked blue) >= {float(best):.10f}  =>  nonDeg(root) >= {float(nondeg):.6f}"
          f"  =>  deg(root) <= {float(N - 1 - nondeg):.6f}   (N={N})")
    print("lambda =", [float(x) for x in lamr])


if __name__ == "__main__":
    main()
