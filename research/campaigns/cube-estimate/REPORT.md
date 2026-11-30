# Cycle 0023: measuring the computational route at degree 24 (steps 1–2)

Starting commit `f989c35`. Design: `DESIGN.md`. Plan: `PLAN.md`.

Even complete success of this cycle would prove only "no vertex of degree
18 or 24". The degree-22 case (≈ 1.8 × 10¹⁵ neighbourhoods; AM24 Table 1)
blocks R(5,5) ≤ 43 regardless.

## 1. Adversarial outcome: two optimizations rejected before computing

**Edge-tail LP (A): rejected.**

- AM24 Table 1 shows why it looked attractive. R(4,5,22) has
  E = 114, with N(e = 114) = 133 and N(e = 113) = 30,976. So a degree-22
  neighbourhood forced to within 1 edge of the maximum would leave about
  3 × 10⁴ graphs instead of 10¹⁵. The minimum tail is just as small:
  N(e = 88) = 3.
- At n = 43, nothing forces such a tail.
  - The LP is closed campaign 8: excess identity plus edge bounds.
  - The per-vertex ranges from cycle 0003 are 50–60 edges wide and
    contain 0.
  - Parity allows a counterexample with a single even-degree vertex, whose
    term the other 42 vertices absorb.
- **Open target (not a computation).** Any argument that pins *one*
  vertex's neighbourhood edge count to within 1–2 of e(4,5,d) or E(4,5,d)
  would shrink the degree-22 case by about 10¹⁰.

**Interleaved pruning (idea 2): rejected.** Partial neighbourhoods don't die
early; local gluing nearly always succeeds (0018: 2,080/2,080 SAT).

## 2. Integrity

- Catalogue `r45_24.g6`: 352,366 graphs, SHA-256 prefix
  `83ca4028f206b2fa`.
- `parents.sh` aborts on a hash or line-count mismatch.

## 3. Step 2: how much can one-vertex grouping save? (`parents*.{sh,py}`; exact)

The relevant parents are the one-vertex deletions of each graph,
canonicalised with nauty.

| quantity | value |
|---|---|
| graphs | 352,366 |
| distinct 23-vertex parents | **5,557,203** (cross-check on the first 1,000 graphs: 22,383 with `delptg`, and 22,383 by an independent Python deletion) |
| parents with exactly 1 child | 3,691,848 (66%) |
| maximum children per parent | **34** |
| minimum cover by parents | ≥ 10,364 (= ⌈352,366 / 34⌉) |
| greedy cover | **75,984** |
| grouping gain | at most 34×; greedy **4.6×** |

**Reading (Empirical, exact on the complete catalogue).**
- Grouping the degree-24 neighbourhoods by one-vertex generalisation
  compresses the instance set by at most 34×, and realistically about 5×.
- Every grouped instance is a relaxation, with one more vertex's 24 edges
  left free, so it is at least as hard as its children. The children are
  already undecided at 900 s.
- So one-level grouping (B) cannot supply the 10³–10⁶× needed.
- Deeper generalisations of the Gauthier–Brown kind (several free edges
  anywhere) compress more, but make each gluing problem harder still.
  Their net effect is unmeasured. This catalogue's low sharing (66% of
  parents unshared, |Aut| = 1 for 96.8%) suggests the R(4,5,24) class is
  "spread out", not clustered.

**Status of B:** closed at one level, with its gain bounded by measurement.
Step 3 (cube sampling) waits for human review per `PLAN.md`.

## Classification
- Proved: none new.
- Empirical (exact, complete catalogue): the §3 table.
- Rejected with reasons: A and idea 2 (§1).
