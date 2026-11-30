# Cycle 0023 design: measuring the computational route (degree-24 case)

## Intent

Measure, on one machine and with hard stop rules, whether gluing at degree 24
is cheap enough to (i) prove the restriction "no (5,5,43)-graph has a vertex
of degree 18 or 24" and (ii) leave the per-neighbourhood gluing route open for
degree 22.

This is **not** a route to R(5,5) ≤ 43 by itself. Degree 22 stays blocked by
about 1.8 × 10¹⁵ neighbourhoods (Angeltveit–McKay 2024, Table 1), whatever
this pilot finds.

## Adversarial check: outcome

- **Edge-tail LP (A): rejected.**
  - It duplicates closed campaign 8 (the excess-identity relaxation).
  - The slack from research log 0003 is 50–60 edges per vertex, against
    tails 1–2 edges wide.
  - Parity allows a lone even-degree vertex whose term the other 42
    vertices absorb.
  - The target it reveals, an argument pinning one vertex's neighbourhood
    edge count to within 1–2 of the extremes, would shrink degree 22 to
    about 3 × 10⁴ graphs. It is recorded as an open idea, not a
    computation.
- **Interleaved pruning (idea 2): rejected.** Research log 0018 found local
  gluing nearly always succeeds (2,080/2,080 SAT), so partial
  neighbourhoods don't die early.
- **Grouping and parents (B): deferred.**
  - Parents and grouped instances are relaxations, so they are at least as
    hard as base instances, which are undecided at 900 s (0/13).
  - Only the cheap ceiling statistic runs now: the number of distinct
    23-vertex parents.
- **Cube-and-conquer (C): kept as the measuring stick.** Degree 24 is the most
  constrained gluing case (585 free variables, against 630 at degree 22).

## Approaches considered for step 3

1. **Kept: first-level cubes on the A-trace of the first W-vertex.** It is
   sound with the existing W-row symmetry break, enumerable by brute force
   over 2²⁴ subsets, and needs no new solver infrastructure.
2. **Rejected for now: lookahead cubing (march_cu).** It means new
   infrastructure, and the brief says not to expand that without evidence.
3. **Rejected for now: second-vertex cubes from the start.** They are used
   only if first-level cubes are mostly undecided.

## Gates (step 3)

Estimated per-instance cost = (number of cubes) × (mean sampled cube time).
Undecided cubes are counted at the limit, which makes the estimate a lower
bound, and are reported separately.

- **STOP** if the estimate is more than 1 CPU-day for any instance.
- **GO to step 4** if it is at most 1 CPU-hour for all 3 instances.
- **UNCERTAIN** otherwise, or if more than 20% of sampled cubes are
  undecided. Then report, and stop by default.

## Constraints

- Commits are authored as ajprjx.
- Append-only ledger; corrections are added, never rewritten.
- Results are classed Proved, Empirical or Estimate.
- Every UNSAT cube is DRAT-checked with drat-trim.
- Total machine time for step 3 is at most 24 h.
