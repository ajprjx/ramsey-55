# Research log 0021: excluding degrees 18 and 24 at n = 43 (pilot, STOP)

**Starting commit:** `068cd9f`. Full write-up:
`research/campaigns/extreme-degree/REPORT.md`, with the encoding proofs in
`SPEC.md`.

- The degree-18 case is the degree-24 case of the complement, so only the
  complete R(4,5,24) catalogue (352,366 graphs) is needed.
- Two suggested constraints are already covered: K4-freeness of
  N(v) ∩ N(x) is vacuous, and the common non-neighbourhood condition is
  subsumed by R4W.
- Aut(H) breaking is worthless: 96.8% of the catalogue is asymmetric, and
  the largest group has order 48.
- E1 adds five proved cardinality bounds (S1 uses H1). Validated one order
  lower: 20/20 true graphs accepted, and the mutated encoding is 0/20
  satisfiable.
- Pilot: 8 stratified neighbourhoods × {E0, E1}, Kissat 4.0.4, 900 s
  limit. **16/16 UNKNOWN**, with ≤ 250 MB memory. Counting the earlier pilot,
  **0 of 13** neighbourhoods were decided. No UNSAT, so no certificates.
- Workload: more than 10 CPU-years for these configurations, with no upper
  bound and no runtime distribution observed.
- **STOP** per the gate. T18/24 remains unproved.
