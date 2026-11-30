"""Exact F2 kernels of the adjacency matrices of the 656 known (5,5,42)-graphs
and of all 42 one-vertex deletions of every 8th known graph (3,444 odd-order
(5,5,41)-graphs).  Kernel weights are enumerated exhaustively (nullity <= 5)."""
import sys, collections, itertools, json
sys.path.insert(0, "/tmp/ramsey55repo/research/campaigns/catalogue-reconstruction")
from extend import load_known

def kernel(rows, n):  # rows: list of int bitmasks (symmetric); returns basis of ker over F2
    piv = {}; R = []
    # gaussian elimination on augmented rows to track combos: solve A x = 0 via column reduction
    M = [(rows[i], 1 << i) for i in range(n)]  # row vectors with tag; kernel of A^T = ker A (symmetric)
    basis = []; red = []
    for vec, tag in M:
        for pv, pt, pb in red:
            if vec >> pb & 1: vec ^= pv; tag ^= pt
        if vec:
            pb = vec.bit_length() - 1; red.append((vec, tag, pb))
        else:
            basis.append(tag)
    for t in basis:  # independent check: each basis vector x satisfies A x = 0
        acc = 0
        for i in range(n):
            if t >> i & 1: acc ^= rows[i]
        assert acc == 0
    assert len(red) + len(basis) == n
    return basis  # combinations of rows summing to 0 = kernel vectors (A symmetric)

def weights(basis):
    ws = []
    for m in range(1, 1 << len(basis)):
        x = 0
        for i, b in enumerate(basis):
            if m >> i & 1: x ^= b
        ws.append(bin(x).count("1"))
    return ws

known = load_known()
full = 1
res = {"42_nullity": collections.Counter(), "42_all_ones_in_ker": 0, "41_nullity": collections.Counter(),
       "41_min_weight": collections.Counter(), "41_weights": collections.Counter()}
for name, nb in known:
    rows = [sum(1 << j for j in nb[i]) for i in range(42)]
    B42 = kernel(rows, 42); res["42_nullity"][len(B42)] += 1
    res["42_all_ones_in_ker"] += all(len(x) % 2 == 0 for x in nb)
for name, nb in known[::8]:          # every 8th known graph, all 42 deletions
    for v in range(42):
        keep = [x for x in range(42) if x != v]; idx = {x: i for i, x in enumerate(keep)}
        rows = [sum(1 << idx[j] for j in nb[x] if j != v) for x in keep]
        B = kernel(rows, 41); res["41_nullity"][len(B)] += 1
        W = weights(B); res["41_min_weight"][min(W)] += 1; res["41_weights"].update(W)
out = (json.dumps({k: dict(sorted(v.items())) if isinstance(v, collections.Counter) else v for k, v in res.items()}))
print(out)
import pathlib
pathlib.Path(__file__).with_name("f2probe_results.json").write_text(out + "\n")
