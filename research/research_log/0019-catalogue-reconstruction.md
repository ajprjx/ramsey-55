# Research log 0019 — 43-vertex reconstruction from the 42-vertex catalogue (closed)

**Starting commit:** `16ec654`. Full write-up:
`research/campaigns/catalogue-reconstruction/REPORT.md`.

- **The premise is false.** The 328 (656 with complements) graphs are the
  *known* (5,5,42)-graphs. Completeness is McKay–Radziszowski's open
  conjecture (McKay's data page; MR97 §4). Since none of the known graphs
  extends, completeness is equivalent to R(5,5)=43 given Theorem 1, so
  assuming it assumes the answer.
- **Theorem 1 (certified):** none of the 656 has a (5,5)-free one-vertex
  extension. All 656 UNSAT proofs were checked by drat-trim, and Glucose
  agrees. This reproduces MR97.
- **Theorem 2 (certified):** all 22,690 re-extensions of the 19,478
  distinct 41-vertex deletion classes are known graphs. Enumeration
  completeness was DRAT-verified for all 19,478, and Glucose agrees.
- **Corollary:** a (5,5,43)-graph shares no 41-vertex induced subgraph
  with any known graph, so the catalogue gives no handle on it.
- **Pairwise compatibility of the known graphs:** density 1.2%, with
  exactly 4 components (280/280/48/48, complement-paired). This is
  empirical and new to the program.
- **Verdict:** stop. The obstruction requires catalogue completeness, which
  is the open problem itself.
