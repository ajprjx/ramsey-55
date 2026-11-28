#!/usr/bin/env python3
"""Campaign: triangle/K4-distribution restrictions on hypothetical
(5,5,43)-graphs. See research/campaigns/triangle-k4-distributions/REPORT.md.

Usage (single documented command, reproducible):
    python3 research/harness/run_campaign.py research/data/r55_42some.g6

Loads the catalogue, validates every graph is genuinely (5,5)-free, then
checks hypothesis H-T1 (every triangle's triple common neighborhood has
size <= 4) exactly against every triangle of every graph -- no sampling.
Writes full per-graph measurements to a JSON file (not printed to stdout,
per the token-efficiency protocol) and prints a compact summary only.
"""
import sys
import json
import pathlib
import hashlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import g6  # noqa: E402


def run(catalogue_path: str, out_path: str) -> None:
    raw = pathlib.Path(catalogue_path).read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest()
    lines = [l for l in raw.decode().splitlines() if l.strip()]

    results = []
    violations = []
    max_triple_size = 0
    total_triangles_checked = 0
    k4_vs_triangle_ok = 0

    for idx, line in enumerate(lines):
        n, nbrs = g6.decode_g6(line)
        if not g6.is_r55_free(n, nbrs):
            violations.append({"index": idx, "reason": "not (5,5)-free"})
            continue

        degs = [len(nbrs[v]) for v in range(n)]
        t_count = g6.triangle_count(n, nbrs)
        k4_count = g6.k4_count(n, nbrs)
        triple_sizes = g6.triple_common_neighborhood_sizes(n, nbrs)

        total_triangles_checked += len(triple_sizes)
        local_max = max(triple_sizes) if triple_sizes else 0
        max_triple_size = max(max_triple_size, local_max)
        if local_max > 4:
            violations.append({
                "index": idx, "reason": "H-T1 violated",
                "max_triple_common_neighborhood": local_max,
            })

        # Independent check of the exact identity 4*K4(G) = sum_triangles |triple
        # common nbhd| -- two separate code paths (k4_count via ordered-triangle
        # extension; triple_common_neighborhood_sizes via unordered triangle scan).
        assert sum(triple_sizes) == 4 * k4_count, (
            f"identity violated at graph {idx}: sum={sum(triple_sizes)} "
            f"4*K4={4 * k4_count}"
        )

        # H-T1's derived global inequality: K4(G) <= Triangles(G)
        # (since 4*K4(G) = sum over triangles of |triple common nbhd| <= 4*Triangles(G))
        if k4_count <= t_count:
            k4_vs_triangle_ok += 1
        else:
            violations.append({
                "index": idx, "reason": "K4(G) <= Triangles(G) violated",
                "k4_count": k4_count, "triangle_count": t_count,
            })

        results.append({
            "index": idx,
            "n": n,
            "degree_sequence": sorted(set(degs)),
            "min_degree": min(degs),
            "max_degree": max(degs),
            "edge_count": sum(degs) // 2,
            "triangle_count": t_count,
            "k4_count": k4_count,
            "max_triple_common_neighborhood": local_max,
            "num_triangles": len(triple_sizes),
        })

    pathlib.Path(out_path).write_text(json.dumps({
        "source_file": catalogue_path,
        "source_sha256": sha256,
        "num_graphs_loaded": len(lines),
        "num_graphs_validated_r55_free": len(results),
        "num_violations": len(violations),
        "violations": violations,
        "per_graph": results,
    }, indent=1))

    print(f"loaded {len(lines)} graphs from {catalogue_path} (sha256 {sha256[:12]}...)")
    print(f"validated (5,5)-free: {len(results)} / {len(lines)}")
    print(f"triangles checked (exact, all): {total_triangles_checked}")
    print(f"max |N(v)∩N(x)∩N(y)| over all triangles, all graphs: {max_triple_size} "
          f"(H-T1 claims <=4: {'HOLDS' if max_triple_size <= 4 else 'VIOLATED'})")
    print(f"K4(G) <= Triangles(G): holds on {k4_vs_triangle_ok}/{len(results)} graphs")
    if violations:
        print(f"VIOLATIONS: {len(violations)} (see {out_path})")
    else:
        print("no violations found")
    print(f"full per-graph results written to {out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    out = sys.argv[2] if len(sys.argv) > 2 else "research/harness/results_HT1.json"
    run(sys.argv[1], out)
