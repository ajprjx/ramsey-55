#!/usr/bin/env python3
"""Edge-rooted decomposition diagnostics on the 42-vertex catalogue (and complements).

For every edge uv: C=N(u)&N(v), A=N(u)-N[v], B=N(v)-N[u], D=rest.
Checks the five region conditions of the characterization lemma (REPORT.md),
region-size bounds, and the range of the cross densities e(A,B), e(C,D) --
the only adjacencies the lemma shows are unconstrained by u,v themselves.
"""
import sys, pathlib, itertools, json
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent.parent / "harness"))
import g6  # noqa: E402


def has_clique(nb, S, k):
    S = list(S)
    def ext(cl, cand):
        if len(cl) == k:
            return True
        for i, x in enumerate(cand):
            if ext(cl + [x], [y for y in cand[i+1:] if y in nb[x]]):
                return True
        return False
    return ext([], S)


def has_indep(nb, S, k):
    S = list(S)
    def ext(cl, cand):
        if len(cl) == k:
            return True
        for i, x in enumerate(cand):
            if ext(cl + [x], [y for y in cand[i+1:] if y not in nb[x]]):
                return True
        return False
    return ext([], S)


def run(path):
    lines = [l for l in open(path).read().splitlines() if l.strip()]
    graphs = []
    for l in lines:
        n, nb = g6.decode_g6(l)
        nb = [set(x) for x in nb]
        graphs.append(("G", n, nb))
        graphs.append(("Gc", n, [set(range(n)) - nb[v] - {v} for v in range(n)]))
    viol = {"ii_AC_K4": 0, "iii_BC_K4": 0, "iv_C_K3": 0, "v_BD_I4": 0, "vi_AD_I4": 0}
    rng = {}
    def upd(k, x):
        lo, hi = rng.get(k, (x, x)); rng[k] = (min(lo, x), max(hi, x))
    edges = 0
    for gi, (kind, n, nb) in enumerate(graphs):
        for u in range(n):
            for v in nb[u]:
                if v < u:
                    continue
                edges += 1
                C = nb[u] & nb[v]; A = nb[u] - nb[v] - {v}; B = nb[v] - nb[u] - {u}
                D = set(range(n)) - nb[u] - nb[v] - {u, v}
                assert len(D) == n - len(nb[u]) - len(nb[v]) + len(C)
                if True:
                    viol["ii_AC_K4"] += has_clique(nb, A | C, 4)
                    viol["iii_BC_K4"] += has_clique(nb, B | C, 4)
                    viol["iv_C_K3"] += has_clique(nb, C, 3)
                    viol["v_BD_I4"] += has_indep(nb, B | D, 4)
                    viol["vi_AD_I4"] += has_indep(nb, A | D, 4)
                eAB = sum(len(nb[a] & B) for a in A)
                eCD = sum(len(nb[c] & D) for c in C)
                upd(kind + " |A|", len(A)); upd(kind + " |B|", len(B))
                upd(kind + " |C|", len(C)); upd(kind + " |D|", len(D))
                upd(kind + " e(A,B)", eAB); upd(kind + " e(C,D)", eCD)
                if A and B:
                    upd(kind + " dens(A,B) x1000", 1000 * eAB // (len(A) * len(B)))
                if C and D:
                    upd(kind + " dens(C,D) x1000", 1000 * eCD // (len(C) * len(D)))
    out = {"graphs": len(graphs), "edges": edges,
           "condition_violations_all_graphs": viol,
           "ranges": {k: list(v) for k, v in sorted(rng.items())}}
    print(json.dumps(out, indent=1))
    return out


if __name__ == "__main__":
    o = run(sys.argv[1] if len(sys.argv) > 1 else "research/data/r55_42some.g6")
    pathlib.Path(__file__).with_name("results.json").write_text(json.dumps(o, indent=1))
