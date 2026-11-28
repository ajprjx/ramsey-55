import networkx as nx

graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if line:
            graphs.append(nx.from_graph6_bytes(line.encode()))

def excess(G):
    n = G.number_of_nodes()
    total = 0
    for v in G.nodes():
        nbrs = set(G.neighbors(v))
        d = len(nbrs)
        nonnbrs = set(G.nodes()) - nbrs - {v}
        e_plus = G.subgraph(nbrs).number_of_edges()
        e_minus = G.subgraph(nonnbrs).number_of_edges()
        term = e_minus - e_plus - 0.5 * d * (n - 2*d)
        total += term
    return total

vals = [excess(G) for G in graphs[:20]]
print("excess() on first 20 real (5,5,42)-graphs:", vals)

# Now: per-vertex term distribution, bucketed by degree, across ALL 328 real graphs
from collections import defaultdict
by_degree_eplus = defaultdict(list)
by_degree_eminus = defaultdict(list)
for G in graphs:
    n = G.number_of_nodes()
    for v in G.nodes():
        nbrs = set(G.neighbors(v))
        d = len(nbrs)
        nonnbrs = set(G.nodes()) - nbrs - {v}
        e_plus = G.subgraph(nbrs).number_of_edges()
        e_minus = G.subgraph(nonnbrs).number_of_edges()
        by_degree_eplus[d].append(e_plus)
        by_degree_eminus[d].append(e_minus)

for d in sorted(by_degree_eplus):
    eps = by_degree_eplus[d]
    ems = by_degree_eminus[d]
    print(f"degree {d}: count={len(eps)}  e(N(v)) range=[{min(eps)},{max(eps)}]  "
          f"e(nonN(v)) range=[{min(ems)},{max(ems)}]")
