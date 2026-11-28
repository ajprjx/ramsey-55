# Research log 0004 — common neighborhoods, triangle counts, and a dead end found honestly

**Date:** 2026-11-28
**Task:** per user direction — investigate combined degree / triangle-count
/ common-neighborhood constraints for hypothetical 43-vertex graphs; use
exact identities first; test against the 328 known graphs; seek something
universal, not catalogue-fitting; label conditional results explicitly;
no large SAT searches; deliver one lemma with proof/counterexample and an
honest payoff assessment.

## Established

- **`cliqueFree_commonNeighborhood`** (`Upper43/CommonNeighborhood.lean`):
  unconditional, Lean-checked (no `sorry`, standard three axioms): for an
  edge `{a,b}` of a `(5,5)`-free graph, `N(a)∩N(b)` is triangle-free.
- **Disclosed immediately, not after the fact:** this exact local fact is
  Angeltveit-McKay's `K∈R(3,5,d)` gluing-method building block. Proving it
  independently (via this repo's own `CliqueFreeOn.of_succ` machinery,
  twice) is not a claim of novelty.
- **`card_commonNeighborhood_le_13`**: conditional on `R(3,5)≤14` (tracked
  as new hypothesis H3). Confirmed tight against real data.
- **A genuinely different (non-gluing) use of the local fact, checked and
  found insufficient:** combined the triangle-counting identity with
  per-vertex `(4,5)`-extremal edge data to look for a global contradiction
  at n=43/42. Computed exactly (not approximately) across the full degree
  range `[17,24]` with both the generic constant (13) and Angeltveit-
  McKay's sharper, unverified-by-me constant (11): no contradiction at any
  degree value, margin 40+ (K=13) or 16+ (K=11) per vertex. This rules the
  combination out cleanly rather than leaving it as an open possibility.

## Discovered

- **H3 (`R(3,5)≤14`) already has a full Lean proof elsewhere**
  (FormalCommons/ramsey, closed 2026-11-18) — a materially different
  situation from H1 (`R(4,5)≤25`, no Lean proof anywhere). If this program
  wants to discharge a hypothesis rather than keep adding conditional
  results, H3 is the concrete, bounded candidate — H1 would require
  redoing or porting Gauthier-Brown's HOL4 argument from scratch; H3 would
  "only" require pinning and importing an existing Lean repo and checking
  its statement matches.
- Real data: across 140,118 edges, common-neighborhood size is exactly
  `[6,13]`, with 13 actually achieved — the generic `R(3,5)=14` bound is
  tight, not slack, which is itself worth knowing before assuming a
  specialized tighter constant (like their `≤11`) is easy to reproduce.

## Computational results

`research/data/common_nbhd_check.py` against all 328 real graphs:
exhaustive over all 140,118 edges for the triangle-free check and size
range; exact (5-graph) spot check of the triangle-counting identity; a
1-graph spot check of non-edge common-neighborhood sizes (not exhaustive
— flagged as such, not needed for the main claims).

The triangle-counting cross-check itself was exact arithmetic over the
known `E(4,5,n)`/`e(4,5,n)` table (8 degree values × 2 constants), not a
search — no solver invoked, consistent with "no large SAT searches."

## Unresolved

- Whether a *tighter* common-neighborhood bound (matching or beating
  Angeltveit-McKay's `d≤11`) is derivable independently — not attempted.
- Whether a sharper triangle *lower* bound (beyond generic `(4,5)`-extremal
  data) exists that could revive the counting cross-check — not found,
  not deeply searched.
- Everything from prior cycles.

## Next task

Decision point, not picked unilaterally. Two concrete candidates now on
the table across cycles 3-4:
1. Import FormalCommons/ramsey as a dependency and discharge H3 for real
   (bounded, known-good source — the closest thing to a "sure win" this
   program has found).
2. Keep hunting for a structural restriction with actual bite — triangle
   counts and common-neighborhoods, tried this cycle, didn't produce a
   contradiction; spectral/eigenvalue methods remain untried (flagged in
   cycle 3, still untried).

## Resource usage

Real compute: exhaustive check over 140,118 real edges (seconds). Lean:
two new theorems, one real build fix (Fintype instance needing explicit
`[DecidableRel G.Adj]`, now a recognized recurring pattern from cycles 1
and 3 — faster to fix this time, diagnosed in one iteration instead of
several). No SAT/LP solver invoked.
