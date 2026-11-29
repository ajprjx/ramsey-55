#!/usr/bin/env python3
"""Cycle 2: per-triangle diagnostic for the paw/diamond LP bound.

Scoped question: does the LP relaxation (1/2)b_T+(2/3)c_T <= d/2, derived
from b_T+c_T<=d-3 and c_T<=9, actually get approached by real triangles at
d in {21,22} (the real data closest to the target range), or is real c_T
always far below 9 -- which would tell us where any sharper bound must come
from?  Exact (Fraction) arithmetic.  Reuses research/harness/g6.py.
"""
import sys
import pathlib
import itertools
from fractions import Fraction as F

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent.parent.parent / "harness"))
import g6  # noqa: E402


def per_triangle_stats(nbrs, s):
    """For each triangle T in induced set s, compute (b_T, c_T, a_T)."""
    verts = list(s)
    sset = set(s)
    out = []
    for a, b, c in itertools.combinations(verts, 3):
        if not (b in nbrs[a] and c in nbrs[a] and c in nbrs[b]):
            continue
        rest = sset - {a, b, c}
        a_T = b_T = c_T = 0
        for w in rest:
            k = (w in nbrs[a]) + (w in nbrs[b]) + (w in nbrs[c])
            if k == 0:
                a_T += 1
            elif k == 1:
                b_T += 1
            elif k == 2:
                c_T += 1
            else:
                raise AssertionError("K4 in N(v) -- should be impossible")
        out.append((a_T, b_T, c_T))
    return out


def run(catalogue_path):
    raw = pathlib.Path(catalogue_path).read_bytes()
    lines = [l for l in raw.decode().splitlines() if l.strip()]

    by_degree = {}  # d -> list of (a_T,b_T,c_T)
    max_cT_by_degree = {}
    worst_lp_gap = {}  # d -> min over triangles of (d/2 - ((1/2)b_T+(2/3)c_T))

    for idx, line in enumerate(lines):
        n, nbrs = g6.decode_g6(line)
        for v in range(n):
            Np = nbrs[v]
            d = len(Np)
            trips = per_triangle_stats(nbrs, Np)
            for (a_T, b_T, c_T) in trips:
                assert a_T + b_T + c_T == d - 3
                by_degree.setdefault(d, []).append((a_T, b_T, c_T))
                max_cT_by_degree[d] = max(max_cT_by_degree.get(d, 0), c_T)
                lp_val = F(1, 2) * b_T + F(2, 3) * c_T
                gap = F(d, 2) - lp_val
                if d not in worst_lp_gap or gap < worst_lp_gap[d]:
                    worst_lp_gap[d] = gap

    print(f"{'d':>3} {'#triangles':>11} {'max c_T':>8} {'theory max c_T=min(9,d-3)':>26} {'min LP gap (d/2 - val)':>22}")
    for d in sorted(by_degree):
        n_tri = len(by_degree[d])
        theory_max_c = min(9, d - 3)
        print(f"{d:>3} {n_tri:>11} {max_cT_by_degree[d]:>8} {theory_max_c:>26} {str(worst_lp_gap[d]):>22}")

    # distribution of c_T at the two degrees nearest the target range
    for d in (21, 22):
        if d in by_degree:
            from collections import Counter
            cnt = Counter(c_T for (_, _, c_T) in by_degree[d])
            print(f"\nc_T distribution at d={d}: {dict(sorted(cnt.items()))}")
            bcnt = Counter(b_T for (_, b_T, _) in by_degree[d])
            print(f"b_T distribution at d={d}: {dict(sorted(bcnt.items()))}")


if __name__ == "__main__":
    cat = sys.argv[1] if len(sys.argv) > 1 else "research/data/r55_42some.g6"
    run(cat)
