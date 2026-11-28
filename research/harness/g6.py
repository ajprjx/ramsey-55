"""Self-contained graph6 decoder and exact graph primitives.

No networkx dependency, deliberately -- matches this repository's existing
independent-verification convention (see `verify_witness.py` at the repo
root). All counts below are computed by direct combinatorial enumeration
over Python ints/sets, exact, no floating point, no sampling.
"""
from __future__ import annotations
import itertools


def decode_g6(line: str) -> tuple[int, list[frozenset[int]]]:
    """Decode one graph6 line to (n, adjacency-as-list-of-neighbor-sets)."""
    raw = line.strip().encode()
    if raw.startswith(b">>graph6<<"):
        raw = raw[10:]
    data = [c - 63 for c in raw]
    n = data[0]
    assert 0 <= n < 63, "only small-header graphs supported"
    data = data[1:]
    bits = []
    for d in data:
        bits += [(d >> i) & 1 for i in (5, 4, 3, 2, 1, 0)]
    need = n * (n - 1) // 2
    assert len(bits) >= need, f"short graph6 line: need {need} bits, got {len(bits)}"
    nbrs: list[set[int]] = [set() for _ in range(n)]
    k = 0
    for j in range(1, n):  # column-major upper triangle, matches networkx convention
        for i in range(j):
            if bits[k]:
                nbrs[i].add(j)
                nbrs[j].add(i)
            k += 1
    return n, [frozenset(s) for s in nbrs]


def has_k_clique(n: int, nbrs: list[frozenset[int]], k: int) -> tuple[int, ...] | None:
    """Exact brute-force search for a k-clique. Only used for small k (<=5) on
    small induced subgraphs (<=24 vertices) -- never a large search."""
    for comb in itertools.combinations(range(n), k):
        if all(comb[j] in nbrs[comb[i]] for i in range(k) for j in range(i + 1, k)):
            return comb
    return None


def complement_nbrs(n: int, nbrs: list[frozenset[int]]) -> list[frozenset[int]]:
    allv = frozenset(range(n))
    return [allv - nbrs[v] - frozenset({v}) for v in range(n)]


def is_r55_free(n: int, nbrs: list[frozenset[int]]) -> bool:
    """Exact check: no K5 and no independent 5-set (via complement K5 check)."""
    if has_k_clique(n, nbrs, 5) is not None:
        return False
    comp = complement_nbrs(n, nbrs)
    if has_k_clique(n, comp, 5) is not None:
        return False
    return True


def triangle_count(n: int, nbrs: list[frozenset[int]]) -> int:
    """Exact global triangle count via T(G) = (1/3) sum_v e(N(v))."""
    total_within_nbhd_edges = 0
    for v in range(n):
        nv = nbrs[v]
        for x in nv:
            total_within_nbhd_edges += len(nbrs[x] & nv)
    assert total_within_nbhd_edges % 6 == 0
    return total_within_nbhd_edges // 6


def k4_count(n: int, nbrs: list[frozenset[int]]) -> int:
    """Exact global K4 count: for each triangle a<b<c, count common neighbors
    d>c (each K4 {a,b,c,d} counted exactly once, via the ordered index)."""
    count = 0
    for a in range(n):
        for b in nbrs[a]:
            if b <= a:
                continue
            common_ab = nbrs[a] & nbrs[b]
            for c in common_ab:
                if c <= b:
                    continue
                common_abc = common_ab & nbrs[c]
                count += sum(1 for d in common_abc if d > c)
    return count


def edges_in_set(nbrs: list[frozenset[int]], s: frozenset[int]) -> int:
    """Exact edge count of the induced subgraph on vertex set s."""
    total = sum(len(nbrs[v] & s) for v in s)
    assert total % 2 == 0
    return total // 2


def triangles_in_set(nbrs: list[frozenset[int]], s: frozenset[int]) -> int:
    """Exact triangle count of the induced subgraph on vertex set s, via
    T(H) = (1/6) sum_{v in s} e(N_H(v))."""
    total = 0
    for v in s:
        nv_s = nbrs[v] & s
        total += sum(len(nbrs[x] & nv_s) for x in nv_s)
    assert total % 6 == 0
    return total // 6


def triple_common_neighborhood_sizes(n: int, nbrs: list[frozenset[int]]) -> list[int]:
    """For every triangle {v,x,y} (v<x<y), the size of N(v) ∩ N(x) ∩ N(y)
    (excluding v,x,y themselves, which can't be self-adjacent anyway).
    This is the quantity hypothesis H-T1 bounds by 4."""
    sizes = []
    for v in range(n):
        for x in nbrs[v]:
            if x <= v:
                continue
            common_vx = nbrs[v] & nbrs[x]
            for y in common_vx:
                if y <= x:
                    continue
                sizes.append(len(common_vx & nbrs[y]))
    return sizes
