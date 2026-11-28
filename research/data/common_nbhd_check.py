import networkx as nx
import itertools

graphs = []
with open("/tmp/r55_42some.g6") as f:
    for line in f:
        line = line.strip()
        if line:
            graphs.append(nx.from_graph6_bytes(line.encode()))

print(f"loaded {len(graphs)} graphs")

# For every EDGE {a,b}, check N(a) cap N(b) is triangle-free, and record its size.
max_common_nbhd_edge = 0
edge_common_sizes = []
bad_edges = 0
for G in graphs:
    for a, b in G.edges():
        common = set(G.neighbors(a)) & set(G.neighbors(b))
        edge_common_sizes.append(len(common))
        max_common_nbhd_edge = max(max_common_nbhd_edge, len(common))
        # check triangle-free within common
        sub = G.subgraph(common)
        has_tri = any(True for _ in nx.triangles(sub).items() if _[1] > 0)
        # more directly: check for any triangle
        tri_count = sum(nx.triangles(sub).values()) // 3
        if tri_count > 0:
            bad_edges += 1

print(f"edges checked across all graphs: {len(edge_common_sizes)}")
print(f"max |N(a) cap N(b)| over all edges: {max_common_nbhd_edge}")
print(f"min: {min(edge_common_sizes)}  common-neighborhood-size distribution (sample stats):")
import statistics
print(f"  mean={statistics.mean(edge_common_sizes):.2f} "
      f"median={statistics.median(edge_common_sizes)} "
      f"max={max(edge_common_sizes)}")
print(f"edges whose common-neighborhood contains a triangle (should be 0): {bad_edges}")

# For every NON-edge {a,b} (a!=b, not adjacent), check N(a) cap N(b) -- is there a similarly
# tight bound, or does it just inherit the single-vertex K4-free bound (no new info)?
max_common_nonedge = 0
nonedge_common_sizes = []
bad_nonedge_k4 = 0
for G in graphs:
    nodes = list(G.nodes())
    non_edges_sample = []
    # full non-edge enumeration is ~42*41/2 - e(G) ~ 450ish per graph; fine to do all.
    comp = nx.complement(G)
    for a, b in comp.edges():  # non-edges of G = edges of complement
        common = set(G.neighbors(a)) & set(G.neighbors(b))
        nonedge_common_sizes.append(len(common))
        max_common_nonedge = max(max_common_nonedge, len(common))
        sub = G.subgraph(common)
        k4 = any(len(c) >= 4 for c in nx.find_cliques(sub))
        if k4:
            bad_nonedge_k4 += 1
    break  # just do first graph as a spot check (full is slow-ish); scale up if needed

print(f"\n[spot check, 1 graph] non-edges checked: {len(nonedge_common_sizes)}")
print(f"max |N(a) cap N(b)| over non-edges (1 graph): {max_common_nonedge}")
print(f"non-edges whose common nbhd has a K4 (should be 0, inherited fact): {bad_nonedge_k4}")

# triangle-counting identity check: sum over edges |N(a)cap N(b)| == 3 * triangle count
for G in graphs[:5]:
    total_common = sum(len(set(G.neighbors(a)) & set(G.neighbors(b))) for a, b in G.edges())
    tri = sum(nx.triangles(G).values()) // 3
    print(f"graph: edges={G.number_of_edges()} triangles={tri} "
          f"sum|common|={total_common} 3*triangles={3*tri} match={total_common==3*tri}")
