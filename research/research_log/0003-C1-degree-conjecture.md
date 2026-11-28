# Research log 0003 — a non-gluing candidate: C1 and its bootstrap

**Date:** 2026-11-28
**Task:** per user direction — find a restriction on hypothetical
43-vertex Ramsey graphs that is not merely an implementation of the
Angeltveit–McKay gluing method; test against real data; formalize only
what survives adversarial testing; explain the payoff before spending
tokens/compute.

## Established

- **Real data, not secondhand summaries.** Downloaded and decoded the
  actual 328-graph catalogue (`users.cecs.anu.edu.au/~bdm/data/
  r55_42some.g6`) with networkx. Confirmed directly: all 328 (and their
  328 complements) are genuinely `(5,5)`-free (max clique 4, max
  independent set 4); edges range 423-438; **every single graph has
  degree exactly in `{19,20,21,22}`**, no exceptions across 13,776
  vertex-degree observations. Verified the "excess identity"
  (McKay–Radziszowski / Angeltveit–McKay) holds exactly on real data.
- **`degree_tight_43`** (`Upper43/DegreeBootstrap.lean`): a new, unconditional
  (modulo two explicit hypotheses — standard three axioms otherwise, no
  `sorry`, no `native_decide`) Lean theorem: *if* H1 (`R(4,5)≤25`) and a
  new conjecture C1 (every `(5,5,42)`-graph has degree in `[19,22]`) both
  hold, every hypothetical `(5,5,43)`-graph has degree in `[19,22]` too —
  tighter than the generic `[18,24]`. Proved via a one-step
  vertex-deletion argument (delete a non-neighbour, apply C1 to the
  resulting 42-vertex graph, note the target vertex's degree didn't
  change) — not gluing, not SAT, not an LP.

## Discovered

- C1 is explicitly described by McKay & Radziszowski (1997) as empirical,
  not proven, and their catalogue's completeness is itself only a strong
  suspicion. This matches what I'd independently guessed before checking
  (logged so future cycles trust verification over guessing, even when
  the guess turns out right).
- The natural proof route for C1 — bound each vertex's neighbourhood/
  non-neighbourhood edge counts via the known exact `E(4,5,n)`/`e(4,5,n)`
  values and the excess identity, then look for a global contradiction at
  degree 17 or 18 — **does not work**: computed the per-vertex term ranges
  for all `d=17..24` and every range comfortably contains zero with ~40-50
  units of slack, easily absorbed across 42 vertices. This is a real,
  checked negative result, not an assumption. Logged with the actual
  numbers in `research/conjectures/C1-degree-19-22.md`.

## Computational results

- `research/data/analyze_r55_42.py`: full statistics on all 328 real
  graphs (+ 328 complements) — exhaustive over the known catalogue, not a
  sample, except the automorphism-group check (sampled 50 of 328 for
  speed; the degree/edge/clique checks are exhaustive over all 328).
- `research/data/excess_check.py`: verified the excess identity holds
  exactly on 20 real graphs (sanity check before trusting the formula),
  then computed real per-degree `e(N(v))`/`e(nonN(v))` ranges across all
  328×42 vertex observations.
- The LP-relaxation feasibility check (hand-computed from the Angeltveit–
  McKay Table 1 values, not run as an actual solver — the arithmetic is
  simple enough that a solver wasn't needed to see the ranges are loose).

## Unresolved

- C1 itself: neither proved nor refuted. No counterexample search was run
  at meaningful scale (honestly out of reach for this session — see the
  conjecture file's "On adversarial testing" section).
- Whether a sharper (non-gluing) argument for C1 exists at all.
- Everything from cycles 1 and 2.

## Next task

Candidates, not yet committed to:
1. Try to sharpen the C1 proof attempt by using more than the crude
   per-vertex range — e.g. a genuine small LP (not hand arithmetic) over
   the full degree-sequence space, which might reveal the crude ranges
   above were too pessimistic once the `Σd(v) = 2e(F)` handshake
   constraint and all 42 vertices' ranges interact simultaneously rather
   than being checked one at a time.
2. Look for a *different* candidate invariant entirely (triangle counts,
   spectral/eigenvalue bounds on the near-regular `[18,24]`-degree graph,
   common-neighbourhood intersection sizes) — C1 was the first candidate
   examined, not necessarily the best one.
3. Accept C1 as a standing open conjecture of this research program (not
   literature-established either way) and move to a different line
   entirely.
No recommendation made; this is a decision point.

## Resource usage

Real compute: downloading and decoding 328 real graphs (~instant),
exhaustive clique/degree/edge checks on all 328 (~seconds), automorphism
sampling on 50 (~tens of seconds, networkx VF2 is slow — would need
`nauty` for the full 328 at any real speed, not attempted). Lean: one new
theorem, several failed build attempts fixing real Mathlib API/instance
issues (Finset vs Set complement cardinality diamonds were the main time
cost, not the mathematical content). No SAT/LP solver software run; the
LP check was done by hand from already-known numbers.
