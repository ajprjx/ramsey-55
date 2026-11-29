# Research log 0018 — neighbourhood structure and overlap compatibility (closed)

**Starting commit:** `1c65453`. Full write-up:
`research/campaigns/nbhd-overlap/REPORT.md`.

- **Phase 1:** read McKay–Radziszowski 1995 directly. The universally
  valid structure is R1 (the per-vertex (3,5)/(4,4) split: internal degree
  ≤ 13 and non-degree ≤ 17), R2 (the proved (4,5,n) edge bounds), R3/R4
  (the unique (3,5,13) and (4,4,17) graphs; 12 graphs for (3,5,12) and 2
  for (4,4,16)), and R5 (the d=24 catalogue). The case split and
  collapsing rules are proof machinery, not restrictions.
- **Phase 2:** all 27,552 real neighbourhoods pass. R3 is confirmed (6,072
  overlaps with \|C\|=13 all in one class; \|C\|=12 hits all 12 classes).
  The edge bounds are loose. There are only 908 real types against
  10¹⁵–10¹⁹ admissible ones; that is an empirical fact, not one the proved
  restrictions explain.
- **Phase 3:** gluing two real neighbourhoods leaves about 85% of the A–B
  pairs free, with ≥ 2,000 completions in every case. Mixed admissible
  pairs: 40/40 compatible, 2,080/2,080 gluings SAT. The rigidity comes from
  D, which is global.
- **Phases 4–5:** Phase 4 skipped; gate failed. The decisive reason is
  scale: the degree window [18,24] for a 43-vertex graph sits on the peak
  of |R(4,5,n)| (10¹⁸–10¹⁹).
