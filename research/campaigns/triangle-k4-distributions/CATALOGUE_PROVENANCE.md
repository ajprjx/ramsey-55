# Catalogue provenance and the 328-vs-656 reconciliation

**Source:** `research/data/r55_42some.g6`, originally downloaded from
`users.cecs.anu.edu.au/~bdm/data/r55_42some.g6` (McKay's own data page,
cited by `research/conjectures/C1-degree-19-22.md`).

**SHA-256:** `067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb`
(328 lines).

**Reconciling "328" vs "656" (both appear in this repository's prior
research logs and conjecture files):** there is no actual discrepancy —
checked directly, not assumed:

- The file contains exactly **328** graph6-encoded graphs, each decoding
  to a valid simple graph on **42** vertices (checked: every line decodes
  without error, `n=42` in every case).
- Every one of the 328 is genuinely `(5,5)`-free: no `K5`, no independent
  5-set (checked exactly, brute-force clique search, not sampled —
  `research/harness/g6.py:is_r55_free`, run over all 328 in
  `run_campaign.py`).
- Computed the 328 complements and checked: **all 328 are pairwise
  distinct from each other, and none is self-complementary or equal to
  the complement of another graph in the list** (checked via exact
  graph6-string set comparison: `|{g6 of the 328}| = 328`,
  `|{g6 of their 328 complements}| = 328`, and these two sets are
  disjoint). So `328 + 328 = 656` distinct graphs, with no double-counting
  and no missing self-complementary case.
- **"656 known (5,5,42)-graphs"** (as this repository's `HYPOTHESES.md`
  and `C1-degree-19-22.md` describe it) means exactly this: McKay's
  catalogue of 328 graphs, plus their 328 (automatically also valid, by
  the clique/independent-set symmetry of complementation)
  (5,5,42)-graphs, with no overlap. Both numbers describe the same single
  dataset; "656" is not a separate or larger catalogue.

**Independent validation, not just re-decoding:** `is_r55_free` is a
from-scratch brute-force exact check (no networkx), run over all 328 as
part of `run_campaign.py`'s mandatory validation step before any
statistic is trusted. All 328 passed.
