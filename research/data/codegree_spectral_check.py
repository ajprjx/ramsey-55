import networkx as nx
import numpy as np
from fractions import Fraction as F

graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if line:
            graphs.append(nx.from_graph6_bytes(line.encode()))

print(f"loaded {len(graphs)} real graphs\n")

# === Check identity: sum_{i!=j} codeg(i,j) = sum_d2 - sum_d ===
for G in graphs[:5]:
    degs = dict(G.degree())
    sum_d = sum(degs.values())
    sum_d2 = sum(d*d for d in degs.values())
    nodes = list(G.nodes())
    total_codeg = 0
    for i in nodes:
        Ni = set(G.neighbors(i))
        for j in nodes:
            if i == j: continue
            Nj = set(G.neighbors(j))
            total_codeg += len(Ni & Nj)
    rhs = sum_d2 - sum_d
    print(f"sum_{{i!=j}} codeg = {total_codeg}   sum_d2-sum_d = {rhs}   match={total_codeg==rhs}")

print()
# === Compare: trivial lower bound lambda1 >= 2m/n  vs
#     lambda1^2 >= tr(A^4)/tr(A^2)  using the REAL tr(A^4) (exact, from real data)
#     vs using the "improved" Cauchy-Schwarz-on-codegree lower bound for tr(A^4)
for G in graphs[:10]:
    n = G.number_of_nodes()
    m = G.number_of_edges()
    A = nx.to_numpy_array(G)
    trA2 = np.trace(A@A)
    trA4 = np.trace(np.linalg.matrix_power(A, 4))
    eigs = np.linalg.eigvalsh(A)
    lambda1_actual = eigs[-1]

    trivial_lambda1_lb = 2*m/n
    ratio_bound_lambda1 = (trA4/trA2)**0.5

    degs = dict(G.degree())
    sum_d = sum(degs.values())
    sum_d2 = sum(d*d for d in degs.values())
    # "improved" CS-based LOWER bound on tr(A^4) using the codegree-sum identity:
    # tr(A^4) = sum_d2 + sum_{i!=j} codeg^2 >= sum_d2 + (sum_d2-sum_d)^2 / (n(n-1))
    cs_codeg_lb = sum_d2 + F((sum_d2-sum_d)**2, n*(n-1))
    improved_ratio_bound = float((cs_codeg_lb/trA2))**0.5 if cs_codeg_lb>0 else 0

    print(f"n={n} m={m}: actual lambda1={lambda1_actual:.3f} | "
          f"trivial_lb={trivial_lambda1_lb:.3f} | "
          f"tr(A^4)/tr(A^2)_actual_sqrt={ratio_bound_lambda1:.3f} | "
          f"improved_CS_tr(A^4)_lb_based_sqrt={improved_ratio_bound:.3f} | "
          f"tr(A^4)_actual={trA4:.0f} tr(A^4)_CS_lb={float(cs_codeg_lb):.0f}")
