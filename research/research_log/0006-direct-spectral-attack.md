# Research log 0006 — R55-006: direct spectral attack, no contradiction found

(Numbered 0006, not 0004 as the brief's filename suggested — 0001-0005
already exist; renumbering preserves them.)

**Starting commit:** `2f82c80`. No code was written this cycle. Per the
mandatory feasibility gate, every candidate below was evaluated
symbolically by hand before any implementation was considered; neither
passed the gate, so none was coded. This is itself compliance with
"do not spend time implementing a solver to confirm an inequality that
can be evaluated symbolically" — the inequalities below are simple enough
to evaluate directly.

## 1. Exact mathematical question investigated

Does a known spectral theorem, combined with the established constraints
(degree `∈[18,24]`, codegree `≤13` both directions), force `ω(G)≥5` or
`α(G)≥5` for a hypothetical `G` on 43 vertices with `ω(G),α(G)≤4`?

Two candidate theorem families were checked, covering both directions
(independence number and clique number) as the brief's §2 asks.

## 2. Theorems used and sources

**A. Hoffman-type ratio bounds (independence number), including the
non-regular generalization.** Classical Hoffman bound (regular case):
`α(G) ≤ n(-λ_min)/(d-λ_min)`. Non-regular generalization — looked up, not
re-derived from a possibly-faulty memory, per the gate: Godsil & Newman,
*Eigenvalue bounds for independent sets*, J. Combin. Theory Ser. B 98
(2008), Corollary 3.6: `α(G) ≤ n(η-δ)/η`, where `η` is the **largest**
Laplacian eigenvalue and `δ` the minimum degree. (A related bound via the
**second-smallest** Laplacian eigenvalue, i.e. algebraic connectivity, was
also derived independently by hand before the literature check, as a
sanity cross-check — see §5.)

**B. Spectral Turán theorem (clique number).** Guiduli (1996) /
Nikiforov (2002), confirmed via its exact, sourced form (not the
half-remembered `(1-1/r)n` version, which the literature check could not
confirm verbatim and which was dropped in favor of the confirmed one):
for a `K_{r+1}`-free graph `G` with `m` edges, `λ(G)² ≤ 2m(1-1/r)`. The
usual (combinatorial) Turán theorem follows from this together with the
trivial `λ(G) ≥ 2m/n`.

## 3. Derived inequalities

**A. Hoffman/Godsil-Newman:** Both the classical and the Godsil-Newman
form are **upper bounds on `α(G)`** — `α ≤ (\text{something})`. No
substitution of our constraints is needed to see the direction problem:
an upper bound on `α` is *consistent with* `α≤4`, never *in tension with
it*. To get a contradiction we need the opposite — a inequality forcing
`α ≥ 5`. This class of theorem cannot supply that, structurally, by what
it proves. The algebraic-connectivity variant derived by hand (§5) was
checked anyway as a cross-check of magnitude, not because the direction
problem could be fixed.

**B. Spectral Turán, with `r=4` (ruling out `K_5`):** need
`λ(G) > \sqrt{2m(1-1/4)} = \sqrt{1.5m}` to force a `K_5`. Lower-bounding
`λ(G)` by the trivial `λ(G) ≥ 2m/n = 2m/43`: substituting and solving
`2m/43 > \sqrt{1.5m}` gives `m > 1.5 \cdot 43^2/4 = 693.375`. The
established degree bound caps `m = e(G) ≤ 43\cdot24/2 = 516` — the
**maximum possible edge count is 516, and the threshold needed is
693.375: 34% above the absolute maximum, not reachable for any
achievable `G`.** The complement: `ω(Ḡ) = α(G)`, `Ḡ` has
`\binom{43}{2}-m \ge 903-516=387` edges at minimum; the same bound on
`Ḡ` needs `\bar m > 693.375`, and `\bar m \le 903-387=516` likewise — the
identical gap, by the degree-range symmetry of `[18,24]` under
complementation (`n-1-d \in [18,24]` too). Checking the complement did
not produce a genuinely different restriction, so no asymmetry to
exploit there.

## 4. Contradiction or meaningful restriction?

**No.** Direction A fails categorically (wrong-direction theorem family —
not a numerical near-miss, a structural mismatch between what the theorem
proves and what a contradiction requires). Direction B fails numerically,
by a wide, non-marginal margin (34% beyond the maximum achievable edge
count), using the trivial spectral-radius lower bound; sharper
lower bounds on `λ(G)` from degree-variance refinements were considered
(e.g. Favaron-Mahéo-Saclé-type bounds using `\mathrm{Var}(d)`) but, given
the degree range's narrowness (`[18,24]`, so `\mathrm{Var}(d)\le 9`), can
raise `λ` only marginally above the average-degree bound — nowhere near
closing a 34%, ~180-edge gap, so these were not pursued further (the gate
says stop once the gap is understood to be unclosable by the next
refinement, not chase every possible sharpening).

## 5. Why the approach succeeds or fails

- **Hoffman-type bounds are the wrong tool class for this problem.**
  Every variant found (classical, Godsil-Newman Laplacian generalization,
  Harant-Richter normalized-Laplacian variant) upper-bounds `α(G)`. They
  are designed to *certify* that a candidate construction has no large
  independent set (their classical use: verifying Ramsey *lower*-bound
  constructions like Paley graphs) — exactly the opposite of what
  disproving a hypothetical graph's existence needs here. An independent
  by-hand check via the second-smallest Laplacian eigenvalue (algebraic
  connectivity `λ_2(L)`) was derived to see if the *direction* could be
  flipped: `\sum_{v\in S}d(v) = x^TLx \ge \lambda_2(L)\cdot\alpha(n-\alpha)/n`
  for independent set `S`, combined with `\sum_{v\in S}d(v)\le 24\alpha`,
  gives `\lambda_2(L) \le 24\cdot43/39 \approx 26.46` — but Fiedler's
  classical inequality (`\lambda_2(L)\le` vertex-connectivity `\le\delta(G)
  \le 24`) already gives a *strictly tighter* bound unconditionally. The
  derived inequality is implied by, and weaker than, an already-known
  general fact — it adds nothing. This confirms the direction-flip doesn't
  rescue the approach either.
- **Spectral Turán fails on magnitude, for a specific, quantifiable
  reason:** the degree bound `[18,24]` caps the average degree (hence the
  cheapest lower bound on `λ`) at exactly 24, while the K5-forcing
  threshold needs `λ` to behave as if the graph had ~35% more edges than
  the degree bound allows at all. This is the same shape of finding as
  cycles 4 and 5 (a real, checked gap, not a loose-bounding artifact) —
  the constraints this program has established (degree, codegree) pin
  the graph's density too precisely for a density-driven spectral
  argument to find room.

## 6. Next single mathematical step justified by this result

Per §6 of the brief, escalation (interlacing, Lovász theta, SDP) is
conditional on the initial approach producing a nontrivial restriction.
**Neither did**, so escalation is not justified this cycle, and none was
attempted. The result does, however, point to a specific next question,
not a vague "try harder": **is there any spectral quantity for which the
established codegree bounds (not just the degree bound) supply a
genuinely *sharper* lower bound on `λ(G)` than the trivial `2m/n`** — since
§4-5 show the bottleneck is specifically the looseness of the
spectral-radius lower bound, not the K5-forcing threshold itself (which
is a correct, standard, unweakened theorem). If no such sharper bound
exists using only degree+codegree data (plausible, given how close the
degree-variance refinement came to changing nothing), that would be
grounds to conclude spectral methods are exhausted for this program at
its current level of established local restrictions, and the next
decision is whether to invest in the Lovász theta/SDP escalation anyway
(expensive, and the brief requires a written justification of what new
information it would exploit before launching it) or redirect entirely.
