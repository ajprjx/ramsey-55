import networkx as nx
import itertools, statistics

graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        G = nx.from_graph6_bytes(line.encode())
        graphs.append(G)

print(f"loaded {len(graphs)} graphs")

all_graphs = graphs + [nx.complement(G) for G in graphs]
print(f"with complements: {len(all_graphs)}")

# dedupe check isn't needed (complement of a graph in the set might itself be in the set
# if self-complementary, but let's not worry about exact 656 vs fewer unique -- just compute
# stats across the full list including complements, matching "328 + their complements = 656").

n_vals = set(G.number_of_nodes() for G in all_graphs)
print("vertex counts:", n_vals)

edge_counts = [G.number_of_edges() for G in all_graphs]
print(f"edge count range: {min(edge_counts)} to {max(edge_counts)}")
print(f"edge count distribution (sample): min={min(edge_counts)} max={max(edge_counts)} "
      f"mean={statistics.mean(edge_counts):.2f}")

all_degrees = []
min_deg_per_graph = []
max_deg_per_graph = []
for G in all_graphs:
    degs = [d for _, d in G.degree()]
    all_degrees.extend(degs)
    min_deg_per_graph.append(min(degs))
    max_deg_per_graph.append(max(degs))

print(f"degree range across ALL vertices of ALL graphs: {min(all_degrees)} to {max(all_degrees)}")
print(f"per-graph min degree range: {min(min_deg_per_graph)} to {max(min_deg_per_graph)}")
print(f"per-graph max degree range: {min(max_deg_per_graph)} to {max(max_deg_per_graph)}")

# verify each is actually (5,5)-free: no K5, no independent 5-set
def has_k5(G):
    for comb in itertools.combinations(G.nodes(), 5):
        if all(G.has_edge(a,b) for a,b in itertools.combinations(comb,2)):
            return True
    return False

# quick clique-number check via networkx (much faster than brute force for larger n)
bad = 0
max_clique_sizes = []
max_indep_sizes = []
for i, G in enumerate(graphs):  # check only the 328 originals (complements mirror exactly)
    cliques = list(nx.find_cliques(G))
    mc = max(len(c) for c in cliques)
    comp = nx.complement(G)
    cliques_c = list(nx.find_cliques(comp))
    mi = max(len(c) for c in cliques_c)
    max_clique_sizes.append(mc)
    max_indep_sizes.append(mi)
    if mc >= 5 or mi >= 5:
        bad += 1
        print(f"  BAD graph {i}: clique={mc} indep={mi}")

print(f"verification: {bad} of {len(graphs)} violate (5,5)-freeness")
print(f"max clique size across all 328: {set(max_clique_sizes)}")
print(f"max indep size across all 328: {set(max_indep_sizes)}")

# automorphism group sizes (on original 328; complement has same |Aut|)
aut_sizes = []
for G in graphs[:50]:  # sample first 50 for speed (full 328 may be slow via networkx VF2)
    GM = nx.algorithms.isomorphism.GraphMatcher(G, G)
    count = sum(1 for _ in GM.isomorphisms_iter())
    aut_sizes.append(count)
print(f"automorphism group sizes (sample of 50): {sorted(set(aut_sizes))}")
print(f"  trivial (|Aut|=1) count in sample: {aut_sizes.count(1)} of {len(aut_sizes)}")
