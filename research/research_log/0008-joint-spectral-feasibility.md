# Research log 0008 — R55-008: joint spectral feasibility (G and Ḝ simultaneously)

(Numbered 0008, not 0006 as the brief's filename suggested — 0001-0007
already exist; renumbering preserves them.)

**Starting commit:** `0c06a66`. Everything below was derived by hand
before any code; one small validation script (5 real graphs, seconds to
run) was used only to sanity-check the derived identities, per the gate
— never to search for a result.

## 1. Candidate theorems/inequalities, with precise basis

Four angles were checked, matching the brief's four investigation points.
None is a named textbook theorem with its own citation except where
stated; two are short, standard linear-algebra facts (Weyl-type
subadditivity) applied to the specific identity `A + Ā = J - I`, which
*is* established project context, not a new assumption.

**(i) `λ_max` subadditivity on `A + Ā = J - I`.** For symmetric matrices,
`λ_max(X+Y) ≤ λ_max(X) + λ_max(Y)` (elementary, Rayleigh quotient).
Applied to `X=A, Y=Ā`: `λ_max(J-I) = n-1 ≤ λ_max(A) + λ_max(Ā)`, i.e.
`λ1(A) + λ1(Ā) ≥ 42` for `n=43`. This is **universal** — true for every
43-vertex graph, uses no `K_5`-freeness yet.

**(ii) Perron–Frobenius: `λ_max(A) ≥ |λ_min(A)|`.** Standard fact for
nonnegative matrices (the Perron eigenvalue dominates all eigenvalues in
modulus). Checked whether this, applied to both `A` and `Ā`, adds
anything beyond (i) — it does not; it is a one-sided bound already
implied by `λ_max` being the Perron root, with no new coupling to
`ω(G),α(G)`.

**(iii) Inertia subadditivity.** For symmetric `X,Y`: `n_+(X+Y) ≤
n_+(X)+n_+(Y)` and `n_-(X+Y) ≤ n_-(X)+n_-(Y)` (standard consequence of
Courant–Fischer). `J-I` has inertia `(1, 0, n-1) = (1,0,42)`. Applied to
`A,Ā`: `n_-(A) + n_-(Ā) ≥ 42`. Also **universal**, same character as (i).

**(iv) Cauchy interlacing via a forced clique.** If `G` contains an
induced `K_r`, interlacing gives `λ_r(G) ≥ λ_r(K_r) = -1`. Explored
whether `ω(G)≤4` (hence at most `K_4`, not `K_5`) still forces enough
*specific* clique structure for this to bite at a scale that matters.
**Not resolved — see §4.**

## 2. Hypotheses and applicability

(i)-(iii) require only that `G` is a simple graph on `Fin 43` with
`Ā = J-I-A` — always true here, no `K_5`-freeness needed, which is
exactly the problem (§3). (iv) requires an actual `K_4` (or smaller
clique) to exist in `G`; `ω(G)≤4` alone does not guarantee `ω(G)=4` —
whether a `K_4` (or even a `K_3`) is *forced* to exist, given the
established degree bound and the fact (cycle 1) that every `N(v)` is
`(4,5)`-free, was not established within this cycle's scope — see §4.

## 3. Exact derivation and numerical consequence for n=43

**(i) combined with spectral Turán (both sides, assuming `ω(G),α(G)≤4`
for contradiction):** `λ1(A) ≤ √(1.5m)`, `λ1(Ā) ≤ √(1.5(903-m))` (cycle
6). Need `√(1.5m)+√(1.5(903-m)) < 42` for *some* achievable `m` to get a
contradiction from (i). This sum, as a function of `m`, is concave and
symmetric about `m=451.5`; on the achievable range `m∈[387,516]` (from
the degree bound) it is minimized at the endpoints:
`√(1.5·387)+√(1.5·516) = 24.09+27.82 = 51.91`. **`51.91 ≥ 42` — no
contradiction, margin ≈10, not close.**

**(iii):** `n_-(A)+n_-(Ā) ≥ 42` is universal — true regardless of whether
`G` is `K_5`-free. It cannot, by construction, produce a Ramsey-specific
contradiction: a true statement about *every* 43-vertex graph says
nothing about which ones are `(5,5)`-free. Checked this explicitly
*before* trying to combine it with anything else, per the gate — no
further derivation was pursued once this was seen.

**Cvetković's inertia bound** (`α(G) ≤ n_0(A)+\min(n_+(A),n_-(A))`,
and dually for `ω(G)` via `Ā`) was considered as the natural way to
connect (iii) to `α,ω`. It fails for the same structural reason Hoffman's
bound failed in cycle 6: it is an upper bound on `α`/`ω`, and an upper
bound can never contradict the assumed upper bounds `α,ω≤4` — regardless
of what (iii) says about the inertia counts jointly. This is not a new
calculation; it is the same direction-mismatch already established,
confirmed to also apply to the inertia form, not just the ratio form, of
Hoffman-type bounds.

## 4. Does any of it contradict the required conditions?

No for (i)-(iii), for the reasons in §3. (iv) is **inconclusive, not
negative** — a genuine open thread, not a dead end, but also not
completed: pinning down whether `G` is forced to contain a `K_4` (so
interlacing has a clique to use at all) needs its own argument beyond
`ω(G)≤4`. A quick, honest check of the easiest version of this (does
`G` contain even a triangle?) resolves trivially and in the *expected*
direction, not a new finding: cycle 1 already established every `N(v)`
is `(4,5)`-free, i.e. `N(v)` itself has no independent 5-set — far
stronger than "not independent," so `G` certainly has triangles (not
news, already implied by existing results). Whether `G` is forced to
contain a `K_4` specifically — which (iv) would need to reach a scale
where it matters (pinning more than 3-4 eigenvalues, out of 43, is not
enough to move the numbers in §3) — was not established, and attempting
to establish it was judged to be more than the "short derivation" the
gate allows for point 4; it would need a separate argument of its own,
with its own feasibility check.

## 5. Catalogue validation — clearly labeled empirical, not proof

Checked on 5 real 42-vertex graphs (seconds to compute, not a search):
`n_-(A)+n_-(Ā)` is `45` or `46` in every case (comfortably above the
universal floor of `41` for `n=42`, consistent with (iii) being
universal and not tight). More informative: **`λ1(A)+λ1(Ā)` is `41.06`-
`41.08` in every case — essentially *tight* against the universal floor
of `41`**, nowhere near the spectral-Turán-implied ceiling of
`~51` computed analogously for `n=42`. This is empirical evidence (not
proof about `n=43`) that real Ramsey-extremal graphs sit at the *low*
end of the subadditivity inequality, far from where approach (i) would
need them to sit for a contradiction — consistent with, and reinforcing,
the margin-10 finding in §3 derived independently of this data.

## 6. Decision: **NO-GO**

(i), (ii), (iii) are exhausted: (i) fails by a clean, non-marginal
margin (~10, both by direct calculation and by real-data pattern);
(ii) adds nothing; (iii) is provably incapable of a Ramsey-specific
contradiction by its own universal character, and the natural way to
connect it to `α,ω` (Cvetković) reproduces cycle 6's direction-mismatch
in inertia form. (iv) is the one genuinely open thread, left honestly
unresolved rather than forced into a false go or no-go — it would need
a separate, bounded investigation (does `ω(G)=4` necessarily, i.e. is a
`K_4` forced, and if so, does interlacing from it move any of the
numbers in §3 at all) before it could be assessed on its own feasibility
gate.

**Spectral approaches now exhausted across four cycles (0005-0008):**
Hoffman-type ratio bounds (classical and non-regular generalizations),
spectral Turán (single-sided and now jointly with `A+Ā=J-I`), the
fourth moment via Cauchy-Schwarz (two distinct couplings), Rayleigh
quotient refinement via degree and codegree data, and now universal
inertia/subadditivity identities for the complement pair. Every route
either produces the wrong-direction bound (upper-bounds `α`/`ω` when a
lower bound is needed) or falls short numerically by a clean,
non-marginal margin, in every case confirmed — not merely asserted —
against real data where applicable.

**Recommendation: move to a different mathematical framework.** The one
undeveloped thread (iv, forced-clique interlacing) is not promising
enough on its own scale (bounding a handful of eigenvalues out of 43) to
justify a dedicated cycle unless a much stronger forced-substructure
result emerges first — and finding such a result is itself likely to be
the hard part, not the interlacing step. Spectral methods built from
this program's established degree/codegree restrictions appear to have
reached diminishing returns; the next cycle should look outside the
spectral family entirely (e.g. structural/combinatorial restrictions not
yet tried, or a literature check for whether any *other* class of
technique — not spectral, not gluing/SAT — has been applied to small
Ramsey upper bounds).
