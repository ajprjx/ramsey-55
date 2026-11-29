# Cycle 1: exploiting the m=4 Theorem 2.2 specialization

Per the agent-loop policy: one cycle, decisive recommendation, no code
beyond what the feasibility gate justifies.

## First requirement — independent verification: a real error found

**The stated identity is wrong, and the error traces back to my own
cycle 13 report.** Both cycle 13 and this task's brief claim "every
neighborhood and non-neighborhood is `K4`-free," used to zero out *both*
`s(K4,G_v^+)` and `s(K4,G_v^-)` in the `m=4` Theorem 2.2 identity. Only
the first half is true. Checked directly against `Basic.lean`'s own
`cliqueFree_nonNeighborhood` (lines 66-72): applying it to the degree
bound's `r=5,s=4` instantiation gives **`(Gᶜ.induce (Gᶜ.neighborSet
v)).CliqueFree 4`** — `K4`-freeness in `Gᶜ`'s *own* adjacency restricted
to the non-neighborhood, i.e. **no independent 4-set** in `G` there —
plus the trivial complement-side `G[nonN(v)].CliqueFree 5` (inherited
`K5`-freeness, not informative). **The non-neighborhood is `(5,4)`-free
(`K5`-free, independent-4-set-free), not `(4,5)`-free.** It is *not*
`K4`-free in `G`'s adjacency. Confirmed computationally beyond doubt:
on the real catalogue, `Σ_v k4(N(v)) = 0` (correct, as claimed) but
**`Σ_v k4(nonN(v)) = 4253`** (nonzero, refuting the "both vanish" claim)
— exactly matching the residual found when testing the stated identity
against real data (see below).

**The corrected identity** (from the `m=4` Theorem 2.2 specialization,
only zeroing `s(K4,G_v^+)`, which *is* legitimately `0`):
```
Σ_v k4(nonN(v)) = Σ_v [ (n/4+2-d(v))·t(N(v)) + (1/2)p(N(v)) + (4/3)q(N(v)) ]
```
— an **inequality-shaped** fact in practice (LHS `≥0` always, being a
count), not a `=0` identity. Verified exactly on all 328 real catalogue
graphs (`n=42` coefficient `12.5`): **zero mismatches** between the two
sides (`check_bound.py`, Fraction arithmetic). This supersedes cycle
13's byproduct identity — that one is corrected here, not retracted:
the derivation and the `s(K4,G_v^+)=0` half were right; the
`s(K4,G_v^-)=0` half was wrong. Cycle 13's `REPORT.md`/research log
carry a pointer to this correction (added, not rewritten, per this
program's standing practice).

## Phase 1 — sign and magnitude, on the corrected identity

Write `G(v) = (51/4-d(v))·t(N(v)) + (1/2)p(N(v)) + (4/3)q(N(v))` (task's
`F(v)`, renamed to avoid implying the false "`=0`" reading). The
corrected fact is `Σ_v G(v) = Σ_v k4(nonN(v)) ≥ 0` — so a contradiction
needs `Σ_v G(v) < 0` to be *forced*, not merely possible.

1. **Triangle-coefficient sign:** `51/4=12.75`. Positive for
   `d(v)≤12`, negative for `d(v)≥13`. **Conditionally** (degree interval
   `[18,24]`, needs H1): always negative (`18>12.75`). **Unconditionally**:
   indeterminate — no unconditional bound on `d(v)` exists without H1.
2. **Bounding the motif terms by triangles — yes, unconditionally, via
   a new lemma.** For a triangle `T={a,b,c}⊂N(v)`, every external
   `w∈N(v)` is adjacent to `0, 1,` or `2` of `T` (never `3` — that's
   `K4`-freeness of `N(v)` itself, unconditional). Splitting further
   by *which* pair, using the already-established triple-common-
   neighborhood bound (`≤4`, cycle 11) on each of the three triangles
   `{v,a,b},{v,a,c},{v,b,c}` (all genuine triangles of `G`, since
   `a,b,c∈N(v)`): the "adjacent to exactly 2 of `T`" count is `≤3` per
   pair (`9` total), via `|N(v)∩N(a)∩N(b)| ≤ 4`, one slot of which is
   always `c` itself. Combined with the trivial `0/1/2` split (`b_T+c_T
   ≤ d(v)-3`), solving the resulting small LP exactly gives:
   **`(1/2)p(N(v)) + (4/3)q(N(v)) ≤ (d(v)/2)·t(N(v))`**, unconditional,
   for `d(v)≥12`. (The edge-codegree bound, `≤13`, was also tried as a
   third constraint; it is valid but turns out *not* to bind the
   optimum — the trivial split and the triple bound alone already
   determine it. Recorded for completeness, not because it helped.)
3. **Does the identity force a sign, or a stronger property?** Not by
   itself — `Σ_v G(v)≥0` is consistent with mixed signs across `v`.
   Combining with the Phase-1-point-2 bound: `G(v) ≤ t(N(v))·(51/4-
   d(v)/2)`. The bracket is positive throughout `[18,24]` (smallest at
   `d=24`: `12.75-12=0.75>0`), so this bound alone does **not** force
   `G(v)≤0` anywhere in the established degree range — short by exactly
   `0.75` (per unit `t(N(v))`) at the most favorable degree, `24`.
4. **Degree/motif-count case restriction:** none forced — see Phase 2.

**Explicitly avoiding the flagged trap:** `Σ_v G(v)≥0` alone proves
nothing about any individual `v`; every claim above is derived from the
Phase-1-point-2 *inequality*, not from the sum being zero (which it
isn't) or non-negative (which only matters once a per-vertex upper
bound is in hand).

## Phase 2 — seeking an eliminable configuration

The `0.75`-at-`d=24` gap is tantalizingly small, so computation (Phase
3) was used immediately to check whether it reflects a genuine
near-miss worth chasing, or a loose relaxation artifact — **per
instruction, computation only to reject/calibrate, not to replace a
derivation.**

**Result: the gap is a relaxation artifact, and real structure misses
by far more than `0.75`, in the *positive* direction.** On the real
catalogue (`n=42`, the only available data; genuine `n=43` `(5,5)`-free
graphs do not exist to test, or the open problem would be settled),
computing `G(v)/t(N(v))` with the `n=43`-hypothetical coefficient
across all `13776` real vertices, grouped by the only degrees that
occur (`C1`-range `[19,22]`, observed not assumed):

| `d(v)` | count | `G(v)/t` min | max | mean |
|---|---:|---:|---:|---:|
| 19 | 2255 | 1.720 | 2.405 | 2.109 |
| 20 | 6075 | 1.035 | 1.682 | 1.435 |
| 21 | 3921 | 0.324 | 1.032 | 0.729 |
| 22 | 1525 | **-0.162** | 0.160 | 0.084 |

A clean, consistent, roughly linear downward trend (~`0.68` per unit of
`d`), crossing zero within the observed range at `d=22`. Two honest
readings, both necessary:

- **The approach is not hopeless at a glance** — the trend, if it
  continued, would put `d=23,24` comfortably negative (extrapolating,
  `G(v)/t ≈ -0.6` to `-1.3`), a real margin, not a razor's edge.
- **But this is an extrapolation from `n=42` data at degrees `[19,22]`,
  not a proof about `n=43` at `[23,24]`.** No real `(5,5,43)`-graph (or
  degree-`23`/`24` analogue) exists to check directly. Treating the
  trend as settled would be exactly the "empirical pattern as theorem"
  mistake this task explicitly forbids.

**Checked against the listed established restrictions, specifically
for whether any yields a tighter *proven* bound** (not just a better
empirical number): tried re-deriving the triple-bound-based constraint
via per-edge codegree *within* `N(v)` directly (`codegree_{N(v)}(a,b) =
|N(v)∩N(a)∩N(b)| ≤ 4`, a cleaner restatement, not a new fact) — confirms
Phase 1's bound, does not improve it. Tried using `α(N(v))≤4` (the
`(4,5)`-freeness independence bound) to lower-bound the "adjacent to
none of `T`" count directly — no clean bound emerged without an
additional, unestablished assumption about how those vertices relate to
each other. **No sharper proof was found this cycle.** The specific gap
— roughly `15%` at the relevant degrees, matching the real/LP-bound
ratio (`0.845` observed minimum slack ratio) — is identified precisely,
not vaguely, but remains unclosed.

## Phase 3 — computational diagnostics (exact)

`check_bound.py` (reuses `research/harness/g6.py`; new exact paw/
diamond counting, Fraction arithmetic throughout):

- `K4`-freeness of every `N(v)`: **0 violations**, confirming the one
  correct half of the original claim (`13776` vertices checked).
- Corrected identity (`Σk4(nonN(v)) = Σ[...]`, `n=42` coefficient):
  **0 mismatches** across all 328 graphs.
- Per-degree `G(v)/t` distribution: table above, full data in
  `results.json` (`13776` rows).

## Phase 4 — feasibility gate

- **Strongest unconditional consequence:** the new lemma
  `(1/2)p(N(v))+(4/3)q(N(v)) ≤ (d(v)/2)·t(N(v))`, plus the corrected
  identity `Σ_v G(v) = Σ_v k4(nonN(v)) ≥0`. Neither alone, nor combined,
  forces any sign or case restriction unconditionally.
- **Stronger conditional consequence (using `[18,24]`, labeled as
  such):** `G(v) ≤ t(N(v))\cdot(51/4-d(v)/2)`, positive throughout the
  range — **no contradiction**, short by `0.75` at the best case
  (`d=24`).
- **Exact path to a contradiction:** would need a proven bound on
  `(1/2)p(N(v))+(4/3)q(N(v))` roughly `15\%` tighter than the one found
  this cycle, specifically at `d\in\{22,23,24\}` — a precise, falsifiable
  target, not a vague aspiration. No such bound was found.
- **Genuinely new relative to completed cycles?** Yes — this exact
  local, per-triangle combinatorial argument (splitting a triangle's
  external neighbors by adjacency count, combining the trivial split
  with the triple-common-neighborhood bound) was not used in cycles
  1-13; it is a different mechanism from cycle 11's global `K4(G)≤
  Triangles(G)` (that one summed crudely over all triangles of `G`;
  this one works triangle-by-triangle *within* a single neighborhood,
  extracting a per-triangle `LP` bound).
- **Main missing lemma:** a proof (not an observation) that
  `motif_part(N(v))` is bounded by something below `(d(v)/2)t(N(v))` by
  roughly `15\%` at high degree — equivalently, a lower bound on the
  "adjacent to none of `T`" count (`a_T`) beyond the trivial `0`, or a
  genuinely different accounting of paws/diamonds within `K4`-free,
  codegree-bounded neighborhoods. No proof strategy was identified
  despite a real attempt (see Phase 2).

## Phase 5 — implementation

Not warranted. The feasibility gate did not identify a concrete,
mathematically credible target with a proof path — only a precisely
specified *gap* and a suggestive but unproven empirical trend. No Lean
formalization attempted (the new lemma is simple enough to formalize
cheaply if ever needed, but doing so now would not advance anything).

## Recommendation

**Borderline, reported plainly rather than forced either way.** This
cycle produced a genuine new unconditional lemma and a real correction
to a standing error — real progress by this program's own standard
(eliminating a false avenue is itself a result). It did **not** meet
the success criterion (no structural case eliminated). The specific
missing lemma is precisely named, and the empirical motivation for it
is unusually clean (a consistent linear trend, not noise) — stronger
grounds for a follow-up than most of this program's past near-misses,
but still short of "a plausible proof strategy," which this cycle
genuinely attempted and did not find.

**If a second cycle is run, it should be narrowly scoped to exactly
one question:** does a sharper proof exist for the paw/diamond bound
within `K4`-free, codegree-`≤13`, triple-bound-`≤4` neighborhoods,
closing roughly `15\%` of the gap at `d\in\{22,23,24\}`? If a short,
focused attempt does not find it, close this direction entirely — the
empirical trend, however clean, is extrapolated from the wrong degree
range (`n=42` at `d\le22`, not `n=43` at `d\ge23`) and must not be
mistaken for evidence on its own.

---

## Cycle 2: closing the direction

Re-scoped to exactly the one question cycle 1 left open. Two hand-derived
tightening attempts:

1. **Merging the three pair-independent-sets** (`S_ab`, `S_ac`, `S_bc`,
   each `≤3` after excluding the opposite triangle vertex, already how
   `c_T≤9` was derived) into one larger forced independent set, which
   would push `c_T` below `9`. They don't merge — cross-group adjacency
   is unconstrained, so the three `≤3` bounds stay separate. No
   improvement.
2. **Triangle-freeness of `b_T^x`** (externals adjacent to exactly one
   fixed vertex `x` of `T`): genuinely new — a triangle inside `b_T^a`
   plus `{v,a}` would be a forbidden `K5`. Combined with `b` or `c`
   (both non-adjacent to all of `b_T^a`) and `α(N(v))≤4`, gives
   `α(b_T^a)≤3`. Triangle-free + independence-`≤3` gives, via the
   classical `R(3,4)=9`, `|b_T^a|≤8` (same for `b`,`c` roles). Real, but
   `8+8+8=24` doesn't bind against the trivial `b_T≤d-3≤21` — never the
   active constraint.

Neither hand route improved the bound, so — per instruction, computation
for falsification, not as a substitute for derivation — checked the
bound directly against every real triangle in the catalogue
(`cycle2/per_triangle.py`, exact integer arithmetic). **Result: the bound
is attained with exact equality by a real triangle at `d=22`** (witness:
catalogue graph `0`, vertex `39`, triangle `{9,30,40}` in `N(39)`,
`a_T=0, b_T=10, c_T=9`, giving `(1/2)(10)+(2/3)(9)=11=d/2` exactly — the
unique LP-optimal integer point, realized, not approximated). The same
exact-equality phenomenon occurs at `d=19,20,21` too (every observed
degree). This is a genuine falsification: **no inequality strictly
sharper than this one, applied uniformly to every triangle, can be
true.** The caveat that the witness is at `n=42` not `n=43` doesn't
rescue the question — the bound is a statement about `(d,b_T,c_T)` alone
and references `n` nowhere, so there is no structural reason to expect
`d=23,24` to behave differently.

**Decision: direction closed.** The short, focused attempt specified by
cycle 1 did not find a sharper bound, and in fact positively ruled one
out. Per the agent-loop policy ("stop early when the direction is a
no-go"; "do not repeat failed inequalities with different constants"),
**no cycle 3 is run.** Full detail in
`research_log/0015-theorem22-m4-cycle2-closed.md`.
