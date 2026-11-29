# Research log 0014 — exploiting the m=4 Theorem 2.2 identity, cycle 1/3

**Starting commit:** `a2b1a42`.

## Error caught: non-neighborhoods are not K4-free

Both this cycle's task brief and my own cycle 13 report claimed "every
neighborhood and non-neighborhood is `K4`-free." Re-checked directly
against `Basic.lean`'s `cliqueFree_nonNeighborhood` (the "First
requirement" instruction): only the neighborhood half is true. The
non-neighborhood is `(5,4)`-free (`K5`-free trivially, independent-
4-set-free genuinely) — **not** `K4`-free in `G`'s own adjacency.
Confirmed computationally beyond doubt: `Σ_v k4(N(v))=0` but
`Σ_v k4(nonN(v))=4253` on the first catalogue graph alone. Corrected
the identity to `Σ_v k4(nonN(v)) = Σ_v[(n/4+2-d(v))t(N(v))+(1/2)p(N(v))
+(4/3)q(N(v))]` (an inequality in effect, `LHS≥0`, not `=0`). Added a
correction pointer to cycle 13's files rather than rewriting them.

## New unconditional lemma

Derived (per-triangle combinatorics within `N(v)`, combining the
trivial `0/1/2`-adjacency split under `K4`-freeness with the already-
established triple-common-neighborhood bound, cycle 11): `(1/2)p(N(v))
+ (4/3)q(N(v)) ≤ (d(v)/2)\cdot t(N(v))`. Genuinely new mechanism (not
cycle 11's global sum, a different per-triangle argument). Verified
the corrected identity exactly on all 328 real graphs (`check_bound.py`,
Fraction arithmetic) — zero mismatches.

## Conditional analysis and the gap

Combined with the degree bound `[18,24]` (labeled conditional, needs
H1): the resulting bound on `G(v)` falls short of forcing `G(v)\le0` by
exactly `0.75` (per unit `t(N(v))`) at the best case, `d=24` — close,
but per Phase 1's own warning, closeness in an abstract LP relaxation
proves nothing on its own.

## Computational diagnostic: a real, striking trend — but not proof

Checked real `G(v)/t` on all `13776` catalogue vertices, by degree
(`[19,22]`, the only degrees observed — `C1`-range, not assumed):
monotonic decrease from `~2.1` (mean, `d=19`) to `~0.08` (mean, `d=22`,
with some vertices already slightly negative). Extrapolating the trend
to `d=23,24` suggests a comfortable margin, not a near-miss — but this
is extrapolation from `n=42` data at the wrong end of the degree range,
not evidence about `n=43`. Tried two routes to a sharper *proof*
(codegree-within-`N(v)` restatement; independence-number-based lower
bound on the "adjacent to none" count) — neither improved the bound.

## Decision

Per the agent-loop policy: a new unconditional theorem was obtained
(permits a follow-up cycle), but the success criterion (an eliminated
structural case) was not met, and no proof strategy was found for the
specific missing lemma identified. Reported as borderline rather than
forced either way — see `research/campaigns/theorem22-m4-specialization/
REPORT.md` for the full write-up and the precise recommendation for any
cycle 2 (narrowly scoped to the one missing-lemma question, with an
explicit instruction to close if a focused attempt fails).
