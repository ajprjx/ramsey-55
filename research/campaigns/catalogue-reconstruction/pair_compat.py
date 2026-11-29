#!/usr/bin/env python3
"""Phase 3 (exact): pairwise deletion-compatibility among the known graphs.

H_i and H_j are 'deletion-compatible' if H_i - u is isomorphic to H_j - v for some u, v
(a necessary condition for both to be deletions of one 43-vertex graph).
Computed from nauty canonical forms of all 27,552 deletions; reports the
compatibility graph on the 656 known graphs, its density and components,
and the vertex-orbit structure of the deletions (orbits under Aut(H)).
"""
import sys, json, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from extend import load_known, to_g6, canon  # noqa: E402


def main():
    known = load_known()
    names = [n for n, _ in known]
    recs = []
    for name, nb in known:
        for v in range(42):
            keep = [x for x in range(42) if x != v]; idx = {x: i for i, x in enumerate(keep)}
            recs.append((name, v, to_g6([{idx[y] for y in nb[x] if y != v} for x in keep], 41)))
    cans = canon([g for _, _, g in recs])
    by_can = collections.defaultdict(list)
    for (name, v, _), c in zip(recs, cans):
        by_can[c].append((name, v))
    per_graph_classes = collections.Counter()
    seen = set()
    for (name, v, _), c in zip(recs, cans):
        if (name, c) not in seen:
            seen.add((name, c)); per_graph_classes[name] += 1
    edges = set(); within = 0
    for c, lst in by_can.items():
        gs = sorted({n for n, _ in lst})
        if len(gs) == 1 and len(lst) > 1:
            within += 1
        for a in range(len(gs)):
            for b in range(a + 1, len(gs)):
                edges.add((gs[a], gs[b]))
    adj = collections.defaultdict(set)
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    comp = {}; comps = []
    for n in names:
        if n in comp:
            continue
        stack = [n]; comp[n] = len(comps); cur = [n]
        while stack:
            x = stack.pop()
            for y in adj[x]:
                if y not in comp:
                    comp[y] = len(comps); stack.append(y); cur.append(y)
        comps.append(cur)
    degs = [len(adj[n]) for n in names]
    mult = collections.Counter(len({n for n, _ in lst}) for lst in by_can.values())
    out = {
        "known graphs": len(names), "deletions": len(recs), "distinct 41-vertex classes": len(by_can),
        "classes shared by k distinct known graphs (k: count)": dict(sorted(mult.items())),
        "deletion orbits per graph (min/max)": [min(per_graph_classes.values()), max(per_graph_classes.values())],
        "compatibility edges": len(edges),
        "density": round(len(edges) / (len(names) * (len(names) - 1) / 2), 5),
        "degree min/mean/max": [min(degs), round(sum(degs) / len(degs), 2), max(degs)],
        "isolated known graphs": sum(1 for d in degs if d == 0),
        "components (sizes, top 10)": sorted((len(c) for c in comps), reverse=True)[:10],
        "number of components": len(comps),
        "complement-closed: G~H iff Gc~Hc": all(((a[:-1] if a.endswith('c') else a + 'c'),
                                                   (b[:-1] if b.endswith('c') else b + 'c')) in edges or
                                                  ((b[:-1] if b.endswith('c') else b + 'c'),
                                                   (a[:-1] if a.endswith('c') else a + 'c')) in edges
                                                  for a, b in edges),
    }
    print(json.dumps(out, indent=1))
    pathlib.Path(__file__).with_name("pair_compat_results.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
