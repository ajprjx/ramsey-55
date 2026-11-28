# Research log 0009 — R55-008 (reframed): a gated survey of joint spectral constraints

(Numbered 0009, not 0006 — 0001-0008 already exist; renumbering
preserves them. Per the user's explicit instruction, this cycle widens
to a genuine survey of spectral-graph-theory candidates — overriding
just the single brief-line "do not conduct a broad literature survey" —
while keeping every other instruction, in particular: *identify a
specific inequality and its exact numerical target before any extended
derivation, or stop immediately.* Every entry below was gated this way
before being developed further than a few lines.)

**Starting commit:** `53a5731`.

## Entry 1 — Lovász theta product bound (new candidate)

**Candidate, with citation:** Knuth, *The Sandwich Theorem*, Electron. J.
Combin. 1 (1994), #A1 — fetched and read directly (`pdftotext` on the
actual PDF, not a secondhand summary). Two distinct facts are in it:

- **(23.2), unconditional:** `ϑ(G)·ϑ(Ḃ) ≥ n` for *every* graph, no
  regularity needed — Knuth states this explicitly: "We can, however,
  prove without difficulty that `ϑ(G)ϑ(Ḃ) ≥ n`."
- **Lemma 24 (the useful direction — an eigenvalue-based *upper* bound
  on `ϑ(G)` itself):** `ϑ(G) ≤ nΛ(-B)/(Λ(B)+Λ(-B))`, where `B` is `G`'s
  own adjacency matrix and `Λ` denotes largest eigenvalue. **Verbatim
  hypothesis, stated immediately before the lemma: "When each vertex of
  `G` has exactly `r` neighbors..."** — i.e. this bound requires `G`
  **regular**. The proof uses regularity essentially: "Since `G` is
  regular, the all-1's vector `1` is an eigenvector of `B`, and the
  other eigenvectors are orthogonal to `1` so they are eigenvectors
  also of `A`" — this simultaneous diagonalization is what makes the
  bound computable in closed form, and it has no analogue for irregular
  `A`.

**Exact numerical target, written down before pursuing further:** if
`ϑ(G)` and `ϑ(Ḃ)` could both be upper-bounded via Lemma 24 using the
spectral-Turán-constrained eigenvalues already in hand, and the product
of those upper bounds were `< 43`, that would contradict the
unconditional `ϑ(G)ϑ(Ḃ)≥43` — a genuine contradiction, if it worked.

**Hypotheses check — the gate fails here, explicitly:** our hypothetical
`G` is not known to be regular. `C1` (the only thing that would give
*anything* resembling near-regularity) is explicitly excluded from this
investigation. I checked whether Lemma 24's construction (`A=J+xB`,
optimizing `x`) survives without regularity via plain Weyl subadditivity
(`Λ(X+Y)≤Λ(X)+Λ(Y)`, which needs no commuting): it does not — the
optimization that makes the regular-case bound sharp relies on exact
eigenvalue correspondence, and the Weyl-subadditivity substitute is
monotonically worse as `x` moves away from `0`, degenerating to the
trivial, useless `ϑ(G)≤n`. The general feasible-matrix definition
(§6, `ϑ₂(G,w)=min Λ(A)` over feasible `A`) *is* well-defined for
irregular graphs, but computing or bounding it without an actual SDP
solve has no known closed form here — and running one is explicitly
excluded ("No large SAT, SDP... searches").

**Catalogue check:** not run. The gate failed on hypotheses before
reaching a testable numerical inequality — there is nothing to validate
against the 42-vertex catalogue yet (Knuth's product bound itself holds
trivially and isn't graph-specific enough to be an interesting
catalogue check).

**Verdict: NO-GO — missing hypothesis (regularity), not a numerical
near-miss.** This is a genuinely different failure mode from every
previous cycle's "right shape, wrong magnitude" findings: here the
*theorem simply doesn't apply* to our object without an assumption
(C1-level regularity, or an SDP) that's off the table.

## Entry 2 — Nordhaus–Gaddum for spectral radius (Terpai's bound)

**Candidate:** Terpai (cited via secondary literature, exact source not
independently re-verified beyond the search snippet — flagged as such):
`λ(G) + λ(Ḃ) ≤ 4n/3 - 1` for any graph.

**Numerical target:** at `n=43`: `λ(G)+λ(Ḃ) ≤ 4·43/3-1 ≈ 56.33`.

**Gate check, immediate:** this is an upper bound on the *same* sum
already analyzed in cycle 8 via plain subadditivity
(`λ(G)+λ(Ḃ)≥42`) and via spectral Turán applied to each side
separately (giving a *minimum* of `51.91` at the achievable edge-count
extremes — i.e. a *tighter*, Ramsey-specific upper bound already in
hand than Terpai's generic `56.33`). Terpai's bound is strictly weaker
than what cycle 8 already derived from the problem's own structure.

**Verdict: NO-GO — dominated by an existing, tighter bound.** No
further derivation attempted; the gate's own "exact numerical
consequence required" step shows immediately that this candidate cannot
add anything.

## Entry 3 — Hoffman's *coloring* bound (distinct from the ratio bound)

**Candidate:** Hoffman's lower bound on chromatic number,
`χ(G) ≥ 1 + λ_max(A)/(-λ_min(A))`. Noted as a *different* theorem from
the independence-ratio bound already excluded from revisiting (that one
upper-bounds `α`; this one lower-bounds `χ`), so checked on its own
merits rather than assumed excluded by name-family alone.

**Gate check:** even granting the strongest possible version of this
bound, a large forced `χ(G)` does **not** force a large `ω(G)` — graphs
with `χ` far exceeding `ω` are classical and well known (Mycielski/
Kneser-type constructions), so there is no path from "`χ(G)` is large"
to "`ω(G)≥5`." The exact numerical target cannot even be written down
meaningfully, because the implication needed doesn't exist in general.

**Verdict: NO-GO — wrong object entirely**, not merely wrong direction
on the same object (as Hoffman's ratio bound was). No further
derivation attempted.

## Entry 4 — de Caen-type small-`|λ_min|` structure theorems

**Candidate (flagged, not developed):** recent results (2025,
surfaced in the literature check but not independently verified in
depth) showing graphs with `|λ_min(A)|` below roughly `n^{1/4}` must be
"close to" a disjoint union of cliques, with de Caen's construction
showing the exponent is sharp.

**Why this was not pursued to a verdict:** applying a precise,
cutting-edge stability theorem correctly requires knowing its *exact*
quantitative error terms (what "close to" means numerically) — getting
this wrong is exactly the kind of mistake this program has repeatedly
flagged as a risk (see cycles 2 and 5's corrections of bad secondhand
summaries). This candidate was not run through the gate to a decision
because the precise statement could not be confirmed within this
cycle's resource discipline (one worker, no long search). It is logged
as **genuinely open, not as a no-go** — a real candidate for a future
cycle that budgets time specifically to pin down the exact theorem
before using it, not a dead end.

## Summary table

| Entry | Candidate | Verdict | Reason |
|---|---|---|---|
| 1 | Lovász theta product + eigenvalue bound | NO-GO | Missing hypothesis (regularity); SDP alternative excluded |
| 2 | Nordhaus-Gaddum spectral radius (Terpai) | NO-GO | Dominated by cycle 8's own bound |
| 3 | Hoffman coloring bound | NO-GO | Wrong object — χ large doesn't force ω large |
| 4 | de Caen small-λmin structure theorems | **Open** | Not verified precisely enough to gate; flagged for a dedicated future check |

## Decisive recommendation

**NO-GO for this cycle's survey, with one explicitly open thread (Entry
4), not three.** Combined with cycles 5-8, the spectral toolkit checked
so far — Hoffman-type bounds (both families now), spectral Turán
(single and jointly), fourth moments, Rayleigh refinements, inertia/
interlacing, and now Lovász theta and Nordhaus-Gaddum variants — is
exhausted at the level of rigor this program can currently apply
without either assuming unestablished regularity or running an excluded
SDP. The one loose end (Entry 4) is worth a future, narrowly-scoped
cycle *if* its exact statement can be pinned down first — not a reason
to keep surveying spectral methods broadly. Recommend the next cycle
either (a) spend a tightly bounded pass confirming Entry 4's exact
statement before deciding whether it's usable, or (b) move to a
non-spectral framework, as recommended at the end of cycle 8.
