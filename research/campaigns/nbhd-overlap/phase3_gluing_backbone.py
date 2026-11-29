#!/usr/bin/env python3
"""Phase 3 (bounded): how rigid is the A-B gluing of two real neighbourhoods?

For a real edge uv of a catalogue graph (or complement): fix every adjacency
except the |A||B| pairs between A=N(u)-N[v] and B=N(v)-N[u]; encode
"no K5 and no independent 5-set" on W as CNF over those pairs; compute the
backbone (pairs whose value is forced in every completion).
  mode 'pair': W = {u,v} u A u B u C   (pure pairwise neighbourhood compatibility)
  mode 'full': W = all vertices        (D fixed too)
Also counts completions up to a cap.  Solver: CaDiCaL via python-sat.
"""
import sys, json, random, itertools, pathlib
from pysat.solvers import Cadical153
sys.path.insert(0, "/tmp/ramsey55repo/research/harness")
import g6  # noqa: E402


def cnf_for(G, u, v, mode):
    n = len(G)
    A = sorted(G[u] - G[v] - {v}); B = sorted(G[v] - G[u] - {u}); C = sorted(G[u] & G[v])
    W = sorted({u, v, *A, *B, *C}) if mode == "pair" else list(range(n))
    var = {}
    k = 0
    for a in A:
        for b in B:
            k += 1; var[(a, b)] = var[(b, a)] = k
    Aset, Bset = set(A), set(B)
    clauses = []
    for S in itertools.combinations(W, 5):
        if not (Aset.intersection(S) and Bset.intersection(S)):
            continue
        free = []; can_clique = True; can_indep = True
        for x, y in itertools.combinations(S, 2):
            if (x, y) in var:
                free.append(var[(x, y)])
            elif y in G[x]:
                can_indep = False
            else:
                can_clique = False
            if not can_clique and not can_indep:
                break
        if can_clique:
            clauses.append([-f for f in free])
        if can_indep:
            clauses.append(list(free))
    truth = {var[(a, b)]: (b in G[a]) for a in A for b in B}
    return k, clauses, truth, (len(A), len(B), len(C))


def analyse(G, u, v, mode, cap=2000):
    k, clauses, truth, sizes = cnf_for(G, u, v, mode)
    s = Cadical153(bootstrap_with=clauses)
    real = [x if truth[x] else -x for x in range(1, k + 1)]
    assert s.solve(assumptions=real), "real graph must satisfy its own CNF"
    forced = sum(1 for lit in real if not s.solve(assumptions=[-lit]))
    cnt = 0
    s2 = Cadical153(bootstrap_with=clauses)
    while cnt < cap and s2.solve():
        m = s2.get_model()[:k]; cnt += 1
        s2.add_clause([-l for l in m])
    return {"|A|,|B|,|C|": sizes, "free pairs": k, "forced": forced,
            "forced fraction": round(forced / k, 4) if k else None,
            "completions (capped)": cnt if cnt < cap else f">={cap}"}


def main():
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    lines = [l for l in open("/tmp/ramsey55repo/research/data/r55_42some.g6").read().split() if l]
    rng = random.Random(1)
    res = {"pair": [], "full": []}
    for _ in range(nsamp):
        gi = rng.randrange(len(lines)); n, nb = g6.decode_g6(lines[gi]); nb = [set(x) for x in nb]
        if rng.random() < 0.5:
            nb = [set(range(n)) - nb[x] - {x} for x in range(n)]
        u = rng.randrange(n); v = rng.choice(sorted(nb[u]))
        for mode in ("pair", "full"):
            r = analyse(nb, u, v, mode); r["graph"] = gi; res[mode].append(r)
    for mode in res:
        fr = [r["forced fraction"] for r in res[mode]]
        uniq = sum(1 for r in res[mode] if r["completions (capped)"] == 1)
        print(f"{mode}: samples={len(fr)} forced fraction min/mean/max = "
              f"{min(fr):.3f}/{sum(fr)/len(fr):.3f}/{max(fr):.3f}; unique completion in {uniq}; "
              f"capped(>=2000) in {sum(1 for r in res[mode] if isinstance(r['completions (capped)'], str))}")
    pathlib.Path(__file__).with_name("phase3_results.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
