#!/usr/bin/env python3
"""Phase 2: proved (4,5)-neighbourhood restrictions vs. all real neighbourhoods.

Proved restrictions (sources in REPORT.md):
  R1  internal degree of x in H=G[N(v)] lies in [d-18, 13]   (R(3,5)=14, R(4,4)=18)
  R2  e(H) in [eLB(d), EUB(d)]   (McKay-Radziszowski 1995, Table 3, proved parts)
  R3  |C|=13 => G[C] is the unique (3,5,13)-graph; |C|=12 => one of 12 (MR95 Table 1)
  R4  |A|=17 => G[A] = Paley(17); |A|=16 => one of 2 (MR95 Table 1)
Canonical forms via nauty `labelg`.  Exact, deterministic.
"""
import sys, json, subprocess, pathlib, collections
import networkx as nx
sys.path.insert(0, "/tmp/ramsey55repo/research/harness")
import g6  # noqa: E402

ELB = {18: 48, 19: 56, 20: 66, 21: 75, 22: 86, 23: 98, 24: 109}
EUB = {18: 88, 19: 97, 20: 105, 21: 114, 22: 122, 23: 130, 24: 132}


def canon_many(graphs):
    data = b"".join(nx.to_graph6_bytes(g, header=False) for g in graphs)
    out = subprocess.run(["labelg", "-q"], input=data, capture_output=True, check=True).stdout
    return out.decode().split()


def induced(nb, S):
    S = sorted(S); idx = {x: i for i, x in enumerate(S)}
    H = nx.Graph(); H.add_nodes_from(range(len(S)))
    for x in S:
        for y in nb[x]:
            if y in idx and x < y:
                H.add_edge(idx[x], idx[y])
    return H


def main():
    lines = [l for l in open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split() if l]
    rows = []; Hs = []
    viol = collections.Counter()
    tight = collections.Counter()
    C12 = []; C13 = []; Abig = 0; maxA = 0
    for gi, l in enumerate(lines):
        n, nb = g6.decode_g6(l)
        nb = [set(x) for x in nb]
        for kind, G in (("G", nb), ("Gc", [set(range(n)) - nb[v] - {v} for v in range(n)])):
            for v in range(n):
                S = G[v]; d = len(S)
                H = induced(G, S); e = H.number_of_edges()
                degs = [H.degree(x) for x in H]
                if not (min(degs) >= d - 18 and max(degs) <= 13):
                    viol["R1"] += 1
                if not (ELB[d] <= e <= EUB[d]):
                    viol["R2"] += 1
                tight["internal deg = 13"] += max(degs) == 13
                tight["internal deg = d-18"] += min(degs) == d - 18
                tight["e = eLB"] += e == ELB[d]
                tight["e = EUB"] += e == EUB[d]
                rows.append({"graph": gi, "kind": kind, "v": v, "d": d, "e": e,
                             "mindeg": min(degs), "maxdeg": max(degs)})
                Hs.append(H)
            for u in range(n):
                for v in G[u]:
                    if v < u:
                        continue
                    C = G[u] & G[v]
                    if len(C) == 13:
                        C13.append(induced(G, C))
                    elif len(C) == 12:
                        C12.append(induced(G, C))
                    A = G[u] - G[v] - {v}
                    maxA = max(maxA, len(A), len(G[v] - G[u] - {u}))
                    Abig += len(A) >= 16
    cans = canon_many(Hs)
    for r, c in zip(rows, cans):
        r["canon"] = c
    by_d = collections.defaultdict(set)
    for r in rows:
        by_d[r["d"]].add(r["canon"])
    c13 = set(canon_many(C13)) if C13 else set()
    c12 = set(canon_many(C12)) if C12 else set()
    edge_hist = collections.Counter((r["d"], r["e"]) for r in rows)
    summary = {
        "neighbourhood instances": len(rows),
        "violations (must be 0)": dict(viol) or {"R1": 0, "R2": 0},
        "distinct isomorphism types": len(set(cans)),
        "types by degree": {d: len(s) for d, s in sorted(by_d.items())},
        "instances by degree": dict(sorted(collections.Counter(r["d"] for r in rows).items())),
        "edge range by degree": {d: [min(r["e"] for r in rows if r["d"] == d), max(r["e"] for r in rows if r["d"] == d),
                                     ELB[d], EUB[d]] for d in sorted(by_d)},
        "tightness counts": dict(tight),
        "|C|=13 overlaps": len(C13), "|C|=13 iso classes (theorem: <=1)": len(c13),
        "|C|=12 overlaps": len(C12), "|C|=12 iso classes (theorem: <=12)": len(c12),
        "max |A| or |B|": maxA, "edges with |A|>=16": Abig,
    }
    print(json.dumps(summary, indent=1))
    out = pathlib.Path(__file__).with_name("phase2_results.json")
    out.write_text(json.dumps({"summary": summary, "edge_hist": {f"{d},{e}": c for (d, e), c in sorted(edge_hist.items())}}, indent=1))


if __name__ == "__main__":
    main()
