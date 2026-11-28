# Research log 0007 — R55-007: can codegree constraints strengthen the spectral bound?

(Numbered 0007, not 0005 as the brief's filename suggested — 0001-0006
already exist; renumbering preserves them.)

**Starting commit:** `16c0dfb`. Per the mandatory feasibility gate, every
inequality below was derived and evaluated by hand before any code was
written; code was then used only to *validate* the derivations against
real data (§5 of the brief), never to search for the result.

## 1. Exact inequality investigated

Whether the established degree bound (`[18,24]`) and the two codegree
bounds (`≤13` each direction, both unconditional) force
`λ_max(A) > 2m/43 + ε` for an `ε` large enough that, combined with the
spectral Turán bound (`λ(G)² ≤ 2m(1-1/4)` for `K_5`-free `G`), a
contradiction follows. From cycle 6: at the maximum achievable `m=516`,
the trivial bound gives `λ ≥ 24.0`; the spectral-Turán threshold needs
`λ > 27.82`. **The gap to close is `ε ≥ 3.82`, a 16% relative
improvement.** This number is the actual target the brief asks about —
written down before any derivation, per the gate.

## 2. Mathematical derivation

**Approach A — Rayleigh quotient with the degree vector.** Using
`x = d` (the degree vector) instead of `x = 1`: `λ1 ≥ d^T A d / d^T d`.
`d^T A d = 2·Σ_{edges}d_i d_j` depends on which pairs are adjacent, not
only on the degree sequence — but since all degrees lie in the narrow
range `[18,24]` (ratio `4/3`), `d` is close to a constant multiple of
`1`, so this quotient cannot deviate far from `2m/n` in either direction.
No way was found to turn the codegree bounds into a guaranteed *lower*
bound on `d^TAd` beyond this — codegree bounds constrain *second*-order
(pairwise-neighbor) structure, not the edge-weighted degree correlations
`d^TAd` needs.

**Approach B — fourth moment, via a genuinely different inequality from
the one already ruled out.** Cycle 5 used `tr(A⁴) ≥ (tr(A²))²/n`
(Cauchy–Schwarz on eigenvalues) compared against an *upper* bound on
`tr(A⁴)` from codegree data — already excluded from repetition. This
cycle uses a different, valid inequality instead: since
`λᵢ⁴ ≤ λ1²λᵢ²` for every `i`, summing gives
**`λ1² ≥ tr(A⁴)/tr(A²)`** — extracting a lower bound on `λ1` *directly*
from the fourth moment, not comparing two bounds on `tr(A⁴)` against each
other. This needs a *lower* bound on `tr(A⁴)` (not the upper bound the
existing codegree lemmas supply). One is available: by Cauchy-Schwarz on
the codegree values themselves (not on eigenvalues), using the identity
`Σ_{i≠j} codeg(i,j) = Σ_v d(v)² - Σ_v d(v)` (derived from first
principles: each `k` contributes `d(k)(d(k)-1)` ordered pairs of
distinct neighbors), convexity gives
`Σ_{i≠j} codeg(i,j)² ≥ (Σd²-Σd)²/(n(n-1))`, hence
`tr(A⁴) = Σd² + Σ_{i≠j}codeg² ≥ Σd² + (Σd²-Σd)²/(n(n-1))` — a real,
substantially tighter *lower* bound on `tr(A⁴)` than the naive `(2m)²/n`
(by roughly 13× at `m=516`, by direct calculation).

**But this does not translate into a better `λ1` bound.** The inequality
`tr(A⁴) ≤ λ1²·tr(A²)` is tight only when nearly all nonzero eigenvalues
have the same magnitude as `λ1` — the opposite of a graph with a spread
eigenvalue spectrum. For graphs like these (moderate density, no special
algebraic structure), it is loose enough that `tr(A⁴)/tr(A²)`
underestimates `λ1²` substantially, *even using the true, exact* `tr(A⁴)`
— confirmed in §5. No amount of tightening the `tr(A⁴)` *lower* bound
rescues this: the bottleneck is the ratio inequality itself, not the
estimate fed into it.

**Approach C — complement symmetry.** Not re-derived numerically, by a
short argument instead: `Ḝ`'s degree bound is `[18,24]` too (`n-1-d`
maps `[18,24]` to itself for `n=43`), and the codegree bounds dualize
exactly (cycle 5, `CommonNonNeighborhood.lean`). Both approaches A and B
depend only on the degree range and the codegree bound value (13), both
identical for `G` and `Ḝ`. There is no asymmetry between `G` and its
complement for either approach to exploit — confirmed by inspection of
which quantities the derivations use, not by repeating the arithmetic.

## 3. Does it improve the spectral lower bound?

**Approach A: yes, but negligibly.** Validated on real data (`m=424-427`,
10 graphs): the degree-vector quotient exceeds `2m/n` by `0.03`-`0.04`
in every case — about **100× too small** to close the needed gap of
`3.82`.

**Approach B: no — it is *weaker* than the trivial bound, not stronger.**
Validated on real data: `tr(A⁴)/tr(A²)` (using the *exact* real `tr(A⁴)`,
not even the improved lower-bound estimate) gives `λ1 ≈ 14.2-14.6`,
against an actual `λ1 ≈ 20.2-20.4` and a trivial bound of `≈20.2-20.3`.
The improved codegree-based `tr(A⁴)` lower bound (`≈173,000-176,000`) is
close to the true value (`≈177,000-181,000`), confirming the estimate
itself is reasonably tight — the ratio inequality is simply the wrong
tool regardless.

## 4. Can it combine with the spectral Turán (K5-free) bound?

No. Approach A's improvement (`+0.03`-`0.04`) is far too small relative
to the `3.82` needed — even granting it uniformly and optimistically at
the maximum edge count, the combined bound is `λ1 ≥ 24.04`, nowhere near
`27.82`. Approach B produces a *weaker* lower bound than the one already
shown insufficient in cycle 6, so it cannot combine to anything useful
either.

## 5. Exact computational validation

`research/data/codegree_spectral_check.py` (exact-arithmetic identity
check via `fractions.Fraction`, floating-point for the eigenvalue
comparisons since no exact closed form is being claimed there):

- `Σ_{i≠j} codeg(i,j) = Σd² - Σd`: confirmed exactly on 5 real graphs.
- Degree-vector Rayleigh quotient vs. trivial bound vs. actual `λ1`: 10
  real graphs, all showing the pattern in §3 (improvement present,
  ~100× too small).
- `tr(A⁴)/tr(A²)` vs. trivial bound vs. actual `λ1`, and the improved
  `tr(A⁴)` lower bound vs. the true `tr(A⁴)`: 10 real graphs, confirming
  §3's finding that the ratio bound underperforms substantially even with
  an accurate `tr(A⁴)` estimate.

A further finding worth recording precisely because it bears on whether
*any* Rayleigh-quotient refinement could ever work here: **the trivial
bound `2m/n` is already within about 0.2% of the true `λ1`** on every
real graph checked. There is very little slack for *any* test-vector
refinement to find, regardless of how it's constructed — this is a
structural property of these near-regular, moderately dense graphs, not
a limitation of the specific vectors tried.

## 6. Final go/no-go decision

**No-go.** Neither approach produces an improvement large enough to be
useful, and Approach B is actively counterproductive. This spectral
avenue — strengthening `λ_max`'s lower bound using degree and codegree
data to feed the spectral Turán theorem — is exhausted at the current
level of established local restrictions, per the brief's stopping
condition. No weaker inequality is being reported as progress.

## 7. Next mathematical direction justified by this result

The finding in §5 (trivial bound already within 0.2% of truth) says
something sharper than "this cycle's two approaches failed": for graphs
this close to regular and this dense, `λ_max` itself is nearly
*determined* by the degree sequence alone, leaving no room for codegree
information to add value through `λ_max` specifically. This suggests the
right next question is not "a better bound on `λ_max`" but **whether a
different eigenvalue entirely** — most plausibly `λ_min`, which is not
pinned down nearly as tightly by degree data alone (cycle 6's Fiedler
cross-check showed only a one-sided cap, not a comparably tight pin) —
or a genuinely different forbidden-substructure spectral theorem (not
the Turán/Hoffman families, both now exhausted) is where remaining
spectral information actually lives. This is a direction, not a method
already checked against the feasibility gate; it would need its own gate
pass before any further derivation.
