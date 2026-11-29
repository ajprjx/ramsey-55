#!/usr/bin/env python3
"""Soundness/falsification checks for the rooted (5,5) blow-up model.

1. Every sampled flag of a REAL rooted blow-up (catalogue graph or complement,
   root uniform over vertices, vertices drawn with replacement = blow-up) must
   be in the generated family.  A miss would make the SDP bound unsound.
2. The generated family is closed under red<->blue (complement symmetry).
3. Real root non-degrees vs. a claimed lower bound (argv[3], optional).
usage: falsify.py n samples_per_graph [claimed_nondeg_lower_bound]
"""
import sys, itertools, random, pathlib
from math import comb
sys.path.insert(0, "/tmp/ramsey55repo/research/harness")
import g6  # noqa: E402

PAIRS = {}


def canon(vc, E, n):
    best = None
    for p in itertools.permutations(range(n)):
        key = (tuple(vc[p[i]] for i in range(n)),
               tuple(E[p[i]][p[j]] for i in range(n) for j in range(i + 1, n)))
        if best is None or key < best:
            best = key
    return best


def load_family(fn, n):
    fam = set()
    for line in open(fn):
        p = line.split()
        if not p or int(p[0]) != n:
            continue
        vc = [int(x) for x in p[2:2 + n]]
        ec = [int(x) for x in p[2 + n:2 + n + comb(n, 2)]]
        E = [[0] * n for _ in range(n)]
        k = 0
        for i in range(n):
            for j in range(i + 1, n):
                E[i][j] = E[j][i] = ec[k]; k += 1
        fam.add(canon(vc, E, n))
    return fam


def main():
    n, S = int(sys.argv[1]), int(sys.argv[2])
    claim = float(sys.argv[3]) if len(sys.argv) > 3 else None
    fam = load_family(f"F_vertices2_edges3__n{n}_unlabeled.txt", n)
    swap = {1: 2, 2: 1, 3: 3}
    sym_bad = sum(1 for vc, ec in fam
                  if (vc, tuple(swap[c] for c in ec)) not in fam
                  and canon(list(vc), unflat(ec, n, swap), n) not in fam)
    print(f"family size {len(fam)}; not closed under red<->blue: {sym_bad}")
    rng = random.Random(0)
    lines = [l for l in open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split() if l]
    miss = 0; tot = 0; min_nondeg = 99
    for l in lines:
        N, nb = g6.decode_g6(l)
        nb = [set(x) for x in nb]
        for G in (nb, [set(range(N)) - nb[v] - {v} for v in range(N)]):
            for _ in range(S):
                root = rng.randrange(N)
                min_nondeg = min(min_nondeg, N - 1 - len(G[root]))
                others = [x for x in range(N) if x != root]
                vs = [rng.choice(others) for _ in range(n)]
                vc = [1 if v in G[root] else 2 for v in vs]
                E = [[0] * n for _ in range(n)]
                for i in range(n):
                    for j in range(i + 1, n):
                        a, b = vs[i], vs[j]
                        E[i][j] = E[j][i] = 3 if a == b else (1 if b in G[a] else 2)
                tot += 1
                miss += canon(vc, E, n) not in fam
    print(f"real rooted blow-up samples: {tot}, not in generated family: {miss}")
    print(f"min real root non-degree over sampled roots: {min_nondeg}"
          + (f"; claimed lower bound {claim}: {'OK' if min_nondeg >= claim else 'VIOLATED'}" if claim is not None else ""))


def unflat(ec, n, swap):
    E = [[0] * n for _ in range(n)]
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            E[i][j] = E[j][i] = swap[ec[k]]; k += 1
    return E


if __name__ == "__main__":
    main()
