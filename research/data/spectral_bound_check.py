from fractions import Fraction as F
import networkx as nx

def analysis(n, max_deg, min_deg, edge_codeg_bound, nonedge_const):
    """
    tr(A^4) = sum_v d(v)^2 + 2*sum_{edges} codeg^2 + 2*sum_{nonedges} codeg^2
    Upper bound pieces (all unconditional given the two codegree lemmas):
      sum_edges codeg^2        <= edge_codeg_bound^2 * e
      sum_nonedges codeg^2     <= sum_{all pairs i<j} (d(i)+d(j)-nonedge_const)^2
                                 = 41*sum_d2 + 4e^2 - 2*nonedge_const*(n-1)*2e + nonedge_const^2*C(n,2)
         (extend to all pairs i<j as an overcount -- valid since terms are >=0... but note:
          (d(i)+d(j)-nonedge_const) could be NEGATIVE for low-degree pairs, in which case its
          square is still a valid upper bound on the non-edge codeg^2 term only where the
          non-edge bound codeg<=d(i)+d(j)-nonedge_const actually applies (non-edges only);
          extending the SUM of SQUARES to all pairs is still a valid upper bound numerically
          since we are only ever adding further nonnegative square terms.)
    Lower bound: tr(A^4) >= (sum_d)^2 / n   [Cauchy-Schwarz on eigenvalues of A^2, i.e. QM-AM]
    Also sum_d2 >= (sum_d)^2/n (Cauchy-Schwarz the other way) -- use this MINIMUM for sum_d2
    to make the upper bound as SMALL (hence most favorable for a contradiction) as possible.
    """
    results = []
    for e in range(n*min_deg//2, n*max_deg//2 + 1):
        sum_d = 2*e
        sum_d2_min = F(sum_d*sum_d, n)  # Cauchy-Schwarz minimum (exact rational)
        C_n_2 = n*(n-1)//2
        nC = nonedge_const
        sum_nonedge_upper = 41*sum_d2_min + 4*e*e - 2*nC*(n-1)*2*e + nC*nC*C_n_2
        # wait: need Σ_{i<j}(d(i)+d(j))^2 = (n-1)*sum_d2 + sum_d^2  (derived identity, check below)
        # Σ_{i<j}(d_i+d_j)^2 = (n-1)Σd^2 + (Σd)^2 - Σd^2 = (n-2)Σd^2+(Σd)^2 ... let's just
        # recompute cleanly and exactly rather than trust hand algebra:
        # Σ_{i<j}(d_i+d_j) = (n-1)*Σd  [standard]
        # Σ_{i<j}(d_i+d_j)^2 = Σ_{i<j}(d_i^2+2 d_i d_j+d_j^2) = (n-1)Σd^2 + 2*Σ_{i<j}d_i d_j
        #   and Σ_{i<j} d_i d_j = [(Σd)^2 - Σd^2]/2
        # so Σ(d_i+d_j)^2 = (n-1)Σd^2 + (Σd)^2 - Σd^2 = (n-2)Σd^2 + (Σd)^2
        sum_sq_pairs = (n-2)*sum_d2_min + sum_d*sum_d
        sum_cross = (n-1)*sum_d  # Σ(d_i+d_j)
        sum_nonedge_upper = sum_sq_pairs - 2*nC*sum_cross + nC*nC*C_n_2

        upper = sum_d2_min + 2*(edge_codeg_bound**2)*e + 2*sum_nonedge_upper
        lower = F(sum_d*sum_d, n)
        results.append((e, lower, upper, upper - lower))
    return results

print("=== n=43, generic degree bound [18,24], codeg<=13 both sides, nonedge_const=28 ===")
res = analysis(43, 24, 18, 13, 28)
# find minimum gap (upper-lower), report a few points
res_sorted = sorted(res, key=lambda r: r[3])
for e, lo, up, gap in res_sorted[:5]:
    print(f"  e={e}: lower={float(lo):.1f} upper={float(up):.1f} gap={float(gap):.1f}")
print(f"  (checked e in full valid range, {len(res)} values; min gap shown above)")
any_contra = any(gap < 0 for _, _, _, gap in res)
print(f"  any contradiction (gap<0) found: {any_contra}")

print("\n=== n=43, C1-conditional degree bound [19,22] (clearly labeled conditional) ===")
res2 = analysis(43, 22, 19, 13, 28)
res2_sorted = sorted(res2, key=lambda r: r[3])
for e, lo, up, gap in res2_sorted[:5]:
    print(f"  e={e}: lower={float(lo):.1f} upper={float(up):.1f} gap={float(gap):.1f}")
any_contra2 = any(gap < 0 for _, _, _, gap in res2)
print(f"  any contradiction (gap<0) found: {any_contra2}")

print("\n=== calibration: same computation on REAL n=42 data (nonedge_const=27 for n=42) ===")
graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if line:
            graphs.append(nx.from_graph6_bytes(line.encode()))
import numpy as np
gaps = []
for G in graphs[:30]:
    A = nx.to_numpy_array(G)
    n = 42
    e = G.number_of_edges()
    trA4 = np.trace(np.linalg.matrix_power(A, 4))
    lower = (2*e)**2 / n
    gaps.append(trA4 - lower)
print(f"  real tr(A^4) - CS_lower_bound, sample of 30 graphs: "
      f"min={min(gaps):.1f} max={max(gaps):.1f} mean={sum(gaps)/len(gaps):.1f}")
print(f"  (all strictly positive as expected -- shows real graphs sit well above the CS floor,")
print(f"   consistent with the theoretical analysis finding no contradiction)")
