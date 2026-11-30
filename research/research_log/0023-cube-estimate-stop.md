# Research log 0023: degree-24 computational route measured (STOP)

**Starting commit:** `f989c35`. Write-up:
`research/campaigns/cube-estimate/REPORT.md`.

- Rejected before computing:
  - the edge-tail LP, which duplicates campaign 8 (slack 50–60 against
    tails of 1–2);
  - interleaved pruning (0018: local gluing always succeeds).
- R(4,5,24) has 5,557,203 distinct 23-vertex parents. One-vertex grouping
  gains at most 34× (greedy 4.6×).
- Cube sampling, 3 instances × 50 first-level cubes, 300 s each:
  - 94 UNSAT, all DRAT-verified;
  - 56 UNKNOWN (30–42%);
  - 0 SAT.
- Times are bimodal: the median UNSAT cube takes under 1 s.
- The censored lower bound is 1,257–2,615 CPU-days per neighbourhood, or
  about 2 × 10⁶ CPU-years for all of degree 24.
- **STOP** under the pre-registered gates (more than 1 CPU-day, and more
  than 20% undecided). Task 6 does not run.
