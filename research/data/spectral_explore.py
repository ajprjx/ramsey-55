import networkx as nx
import numpy as np
import itertools

graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if line:
            graphs.append(nx.from_graph6_bytes(line.encode()))

print(f"loaded {len(graphs)} real (5,5,42)-graphs\n")

# === Step 1: verify the tr(A^4) identity exactly on real data ===
# tr(A^4) = sum_v d(v)^2 + sum_{i != j} codeg(i,j)^2
for G in graphs[:5]:
    A = nx.to_numpy_array(G)
    n = A.shape[0]
    trA4_direct = np.trace(np.linalg.matrix_power(A, 4))
    degs = dict(G.degree())
    sum_d2 = sum(d*d for d in degs.values())
    codeg_sq_sum = 0
    nodes = list(G.nodes())
    for i in nodes:
        Ni = set(G.neighbors(i))
        for j in nodes:
            if i == j: continue
            Nj = set(G.neighbors(j))
            c = len(Ni & Nj)
            codeg_sq_sum += c*c
    identity_rhs = sum_d2 + codeg_sq_sum
    print(f"tr(A^4)={trA4_direct:.1f}  sum_d2+codeg_sq={identity_rhs}  match={abs(trA4_direct-identity_rhs)<1e-6}")

print()
# === Step 2: the new non-edge common-non-neighborhood bound, verified on real data ===
# Claim: for non-adjacent i,j, |nonN(i) cap nonN(j)| <= 13  (derived from applying the
# edge-triangle-free lemma to the complement graph).
# Equivalently: codeg(i,j) <= d(i)+d(j)-28  for non-adjacent i,j  (n=42 version: -27 not -28;
# let's just check the DIRECT claim on the real 42-vertex graphs with their own n=42,
# so the constant is (n-2) - 13 = 40-13=27, i.e. codeg(i,j) <= d(i)+d(j)-27 for n=42.)
n_check = 42
max_common_nonadj = 0
violations = 0
total_nonadj_checked = 0
for G in graphs:
    comp = nx.complement(G)
    for i, j in comp.edges():  # non-edges of G
        total_nonadj_checked += 1
        noni = set(G.nodes()) - set(G.neighbors(i)) - {i}
        nonj = set(G.nodes()) - set(G.neighbors(j)) - {j}
        common_non = noni & nonj
        max_common_nonadj = max(max_common_nonadj, len(common_non))
        if len(common_non) > 13:
            violations += 1
print(f"[real 42-vertex data] non-adjacent pairs checked: {total_nonadj_checked}")
print(f"max |nonN(i) cap nonN(j)| over non-adjacent pairs: {max_common_nonadj}")
print(f"violations of <=13 bound: {violations}")
