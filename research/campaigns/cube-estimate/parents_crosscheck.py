#!/usr/bin/env python3
"""Independent check of parents.sh on the first 1000 catalogue graphs: delete each
vertex in Python, canonicalize with labelg, count distinct classes."""
import sys, subprocess, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "extreme-degree"))
import rooted_sat as r
sys.path.insert(0, str(pathlib.Path(__file__).parents[1] / "catalogue-reconstruction"))
from extend import to_g6, canon
out = []
for line in open(sys.argv[1]).read().split()[:1000]:
    n, adj = r.decode_g6(line)
    for v in range(n):
        keep = [x for x in range(n) if x != v]; idx = {x: i for i, x in enumerate(keep)}
        out.append(to_g6([{idx[y] for y in adj[x] if y != v} for x in keep], n - 1))
can = canon(out)
print(f"first1000_python={len(set(can))} deletions={len(out)}")
