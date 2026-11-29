#!/usr/bin/env python3
"""Exact rational certificate from a flag.cpp/CSDP run (Python port of the
logic in Lidicky-Pfender's rounding_Integer.sage).

Bound = min_i ( c_i - sum_j <A_{i,j}, Xr_j> ), Xr_j = B^T D B with B, D
rational (common denominator DEN) and D >= 0, so each Xr_j is exactly PSD.
A entries are integers in the .dat-s; c_i are rationals with denominator
dividing `scale` (= C(n,2) for the edge-density objective).
Usage: roundcert.py problem.dat-s problem.dat-s.result scale [den]
"""
import sys
from fractions import Fraction as F
import numpy as np


def read_problem(fn):
    f = open(fn)
    m = int(f.readline()); nb = int(f.readline())
    sizes = [int(x) for x in f.readline().split()]
    c = [float(x) for x in f.readline().split()][:m]
    A = {}  # (i, block) -> list of (r, col, val)
    for line in f:
        p = line.split()
        if not p:
            continue
        i, b, r, col = int(p[0]), int(p[1]), int(p[2]), int(p[3])
        v = p[4]
        if i == 0 or sizes[b - 1] < 0:
            continue
        iv = int(float(v)); assert float(v) == iv, "non-integer A entry"
        A.setdefault((i, b), []).append((r - 1, col - 1, iv))
    return m, sizes, c, A


def read_X(fn, sizes):
    f = open(fn); f.readline()
    X = {b: np.zeros((s, s)) for b, s in enumerate(sizes, 1) if s > 0}
    for line in f:
        p = line.split()
        if len(p) == 5 and p[0] == '2':
            b, r, col, v = int(p[1]), int(p[2]) - 1, int(p[3]) - 1, float(p[4])
            if sizes[b - 1] > 0:
                X[b][r, col] = v; X[b][col, r] = v
    return X


def round_psd(M, den):
    w, V = np.linalg.eigh(M)
    n = M.shape[0]
    Bi = [[int(round(V[k, i] * den)) for k in range(n)] for i in range(n)]  # row i = eigvec i
    Di = [max(0, int(round(w[i] * den))) for i in range(n)]
    # Xr = sum_i D_i b_i b_i^T, scaled by den^3
    Xr = [[0] * n for _ in range(n)]
    for i in range(n):
        if Di[i] == 0:
            continue
        bi = Bi[i]; d = Di[i]
        for r in range(n):
            t = d * bi[r]
            if t:
                row = Xr[r]
                for s in range(n):
                    row[s] += t * bi[s]
    return Xr  # exact integer matrix = den^3 * Xr_true, PSD by construction


def main():
    prob, sol, scale = sys.argv[1], sys.argv[2], int(sys.argv[3])
    den = int(sys.argv[4]) if len(sys.argv) > 4 else 10**8
    m, sizes, c, A = read_problem(prob)
    X = read_X(sol, sizes)
    cs = [F(round(ci * scale), scale) for ci in c]
    assert all(abs(float(cs[i]) - c[i]) < 1e-12 for i in range(m)), "constants not k/scale"
    # float sanity check
    fl = [c[i] - sum(v * X[b][r, col] * (1 if r == col else 2)
                     for (ii, b), es in A.items() if ii == i + 1 for (r, col, v) in es)
          for i in range(0)]
    bysub = {}
    for (i, b), es in A.items():
        bysub.setdefault(i, []).append((b, es))
    fl = []
    for i in range(1, m + 1):
        s = 0.0
        for b, es in bysub.get(i, []):
            for r, col, v in es:
                s += v * X[b][r, col] * (1 if r == col else 2)
        fl.append(c[i - 1] - s)
    print("float bound  min_i =", min(fl))
    Xr = {b: round_psd(M, den) for b, M in X.items()}
    D3 = den ** 3
    best = None; arg = None
    for i in range(1, m + 1):
        s = 0
        for b, es in bysub.get(i, []):
            Xb = Xr[b]
            for r, col, v in es:
                s += v * Xb[r][col] * (1 if r == col else 2)
        val = cs[i - 1] - F(s, D3)
        if best is None or val < best:
            best, arg = val, i
    print("exact rational bound delta >=", best, "~", float(best), "(tight constraint", arg, ")")
    print("1/delta + 1 =", float(1 / best + 1) if best > 0 else None)


if __name__ == "__main__":
    main()
