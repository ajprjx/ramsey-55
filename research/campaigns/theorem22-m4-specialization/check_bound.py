#!/usr/bin/env python3
"""Diagnostic for the m=4 Theorem 2.2 specialization and the sharper
per-triangle motif bound derived by hand this cycle (see REPORT.md).

For every vertex v of every real (5,5,42)-graph in the catalogue:
  - confirms K4-freeness of N(v) (cycle 1's unconditional fact, re-checked here)
  - computes t(N(v)), p(N(v)) [paws], q(N(v)) [diamonds] exactly
  - compares the derived unconditional bound (1/2)p+(4/3)q <= (d/2)*t against
    the real values, to see how close real neighborhoods get to it
  - verifies the actual n=42 specialization of the identity sums to exactly 0

Reuses research/harness/g6.py (cycle 11) for decoding and triangle counts;
paw/diamond counting is new, independent, exact (Fraction arithmetic
throughout -- no floating point).
"""
import sys
import json
import pathlib
from fractions import Fraction as F
import itertools

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent.parent / "harness"))
import g6  # noqa: E402


def k4_count_in_set(nbrs, s):
    c = 0
    for quad in itertools.combinations(s, 4):
        edges = sum(1 for x, y in itertools.combinations(quad, 2) if y in nbrs[x])
        if edges == 6:
            c += 1
    return c


def paw_diamond_triangle_counts(nbrs, s):
    """Single pass: exact triangle, paw, diamond counts within induced set s."""
    verts = list(s)
    t = sum(1 for a, b, c in itertools.combinations(verts, 3)
            if b in nbrs[a] and c in nbrs[a] and c in nbrs[b])
    p = 0
    q = 0
    for quad in itertools.combinations(verts, 4):
        edges = [(x, y) for x, y in itertools.combinations(quad, 2) if y in nbrs[x]]
        ne = len(edges)
        if ne == 4:
            deg = {v: 0 for v in quad}
            for x, y in edges:
                deg[x] += 1
                deg[y] += 1
            if sorted(deg.values()) == [1, 2, 2, 3]:
                p += 1
        elif ne == 5:
            q += 1
    return t, p, q


def run(catalogue_path, out_path):
    raw = pathlib.Path(catalogue_path).read_bytes()
    lines = [l for l in raw.decode().splitlines() if l.strip()]

    per_vertex = []
    identity_sums = []
    k4_violations = 0

    for idx, line in enumerate(lines):
        n, nbrs = g6.decode_g6(line)
        total = F(0)
        for v in range(n):
            Np = nbrs[v]
            d = len(Np)
            if k4_count_in_set(nbrs, Np) != 0:
                k4_violations += 1
            t, p, q = paw_diamond_triangle_counts(nbrs, Np)
            motif_part = F(1, 2) * p + F(4, 3) * q
            bound_half_d_t = F(d, 2) * t
            # actual n=42 specialization term for this vertex (coefficient n/4+2):
            term_n42 = (F(n, 4) + 2 - d) * t + motif_part
            total += term_n42
            per_vertex.append({
                "graph": idx, "v": v, "d": d, "t": t, "p": p, "q": q,
                "motif_part": str(motif_part), "bound_d_over_2_t": str(bound_half_d_t),
                "slack": str(bound_half_d_t - motif_part),
            })
        identity_sums.append(str(total))

    bad_identity = [s for s in identity_sums if s != "0"]

    slacks = [F(row["slack"]) for row in per_vertex if row["t"] > 0]
    min_slack_ratio = min((F(row["slack"]) / row["t"] for row in per_vertex if row["t"] > 0),
                          default=None)

    summary = {
        "num_graphs": len(lines),
        "num_vertices_checked": len(per_vertex),
        "k4_violations_in_any_N(v)": k4_violations,
        "identity_n42_mismatches": len(bad_identity),
        "min_slack_per_triangle (bound_d/2*t - actual motif_part, divided by t, min over all v)":
            str(min_slack_ratio),
        "num_vertices_with_slack_per_triangle_under_1":
            sum(1 for row in per_vertex if row["t"] > 0
                and F(row["slack"]) / row["t"] < 1),
    }

    pathlib.Path(out_path).write_text(json.dumps(
        {"summary": summary, "per_vertex": per_vertex}, indent=1))

    print(json.dumps(summary, indent=1))
    print(f"full per-vertex data written to {out_path}")


if __name__ == "__main__":
    cat = sys.argv[1] if len(sys.argv) > 1 else "research/data/r55_42some.g6"
    out = sys.argv[2] if len(sys.argv) > 2 else "research/campaigns/theorem22-m4-specialization/results.json"
    run(cat, out)
