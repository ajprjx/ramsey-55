# Triangle/K4-distribution harness

Minimal, deterministic, standard-library-only Python harness for the
triangle/K4-distribution campaign (`research/campaigns/
triangle-k4-distributions/`). No networkx, no SAT/SDP, no enumeration
beyond exact per-graph combinatorics on the existing 42-vertex catalogue.

## Files

- `g6.py` — self-contained graph6 decoder (no networkx dependency,
  matching this repo's `verify_witness.py` convention) plus exact graph
  primitives: `(5,5)`-freeness validation, triangle count, K4 count, and
  the triple-common-neighborhood sizes hypothesis H-T1 is about.
- `run_campaign.py` — the one documented entry point.

## Reproducible command

```bash
python3 research/harness/run_campaign.py research/data/r55_42some.g6
```

Prints a compact summary (graph count, SHA-256, violation count, the
exact maximum triple-common-neighborhood size found, whether `K4(G) ≤
Triangles(G)` holds everywhere) and writes full per-graph measurements to
`research/harness/results_HT1.json` (committed — ~90KB, small enough to
keep; regenerate with the command above if needed).

Runtime: ~90s on all 328 graphs (dominated by the exact, un-sampled
triangle enumeration — `~1,330` triangles per graph, `435,797` total).
