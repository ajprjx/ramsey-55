# Research log 0010 — closing Entry 4; spectral avenue fully exhausted

**Starting commit:** `c39cf2b`. Bounded follow-up to cycle 9's one
explicitly-open thread, not a new cycle brief — resolving it before any
pivot, per the recommendation at the end of 0009.

## Entry 4, resolved: small-`|λ_min|`-forces-large-clique

Fetched the actual paper (arXiv:2509.03490, "From small eigenvalues to
large cuts, and Chowla's cosine problem") directly rather than trust the
earlier secondhand summary, which had mischaracterized it as a vague
"close to a disjoint union of cliques" statement. **The real theorem is
sharper and directly on-point:** for a graph with average degree `d`
and smallest adjacency eigenvalue `|λ_n| ≤ d^γ`, it contains a clique of
size `d^{1-O(γ)}`. This is a genuine lower bound on clique size from a
small-`|λ_min|` hypothesis — exactly the right shape for this program's
purposes, unlike every Hoffman/Cvetković-family bound tried in cycles
6-9 (all of which bound `α`/`ω` from *above*).

**Numerical target, written down before checking data:** our average
degree is `d ≈ 18-24`. For the theorem to force `ω(G)≥5`, need
(generously, taking the hidden constant in `O(γ)` to be `1`)
`d^{1-γ} ≥ 5`, i.e. `γ ≤ 1 - \ln5/\ln d ≈ 0.47` at `d≈21`. So the
hypothesis needed is **`|λ_min(A)| ≤ d^{0.47} ≈ 4.2`.**

**Checked against real data** (clearly empirical, about the known
42-vertex graphs, not proof for `n=43`): across all 328 known graphs,
**`|λ_min(A)|` is `6.13`-`6.57`**, giving an *actual* `γ ≈ 0.60-0.63` —
comfortably above the `0.47` needed, not a close call. This matches
plain heuristic expectation (a graph at ~50% density on 42-43 vertices
has eigenvalues spread over a range set by `d`, typically giving
`|λ_min|` on the order of `√d ≈ 4.5-5`, already in the same ballpark as
what's observed, and the *specific* Ramsey-extremal structure here
doesn't push it down toward the much smaller `4.2` the theorem would
need).

**Verdict: NO-GO.** Same failure mode as Entry 1 (Lovász theta) —
missing hypothesis, not a numerical near-miss — now confirmed with an
exact threshold and a real-data check, not left speculative.

## Spectral avenue: fully exhausted, no open threads

With Entry 4 closed, every candidate raised across cycles 5-10 has a
definitive verdict — none open:

| Family | Cycle | Verdict |
|---|---|---|
| Hoffman ratio bound (incl. Godsil-Newman non-regular form) | 6 | NO-GO — wrong direction |
| Spectral Turán (single-sided) | 6 | NO-GO — margin ~34% in edges |
| Rayleigh refinement (degree vector, codegree-weighted) | 7 | NO-GO — ~100x too small |
| 4th moment / Cauchy-Schwarz (two distinct couplings) | 5, 7 | NO-GO — ratio inequality itself too weak here |
| λ_max subadditivity + spectral Turán jointly | 8 | NO-GO — margin ~10 |
| Inertia subadditivity (Weyl) | 8 | NO-GO — provably universal, not Ramsey-specific |
| Lovász theta (product + eigenvalue bound) | 9 | NO-GO — regularity hypothesis missing |
| Nordhaus-Gaddum (Terpai) | 9 | NO-GO — dominated by an existing bound |
| Hoffman coloring bound | 9 | NO-GO — wrong object (χ vs ω) |
| Small-`\|λ_min\|` clique-forcing (de Caen-adjacent) | 9-10 | **NO-GO — missing hypothesis, confirmed** |

No candidate remains unexamined that this program has identified.
**Recommend closing the spectral line of attack entirely** rather than
continuing to survey further variants — the pattern across ten cycles
is consistent enough (either the wrong direction, or a real but
insufficient magnitude, or a hypothesis this graph's structure doesn't
satisfy) that further spectral candidates are unlikely to behave
differently without a qualitatively different piece of information this
program doesn't have.

## Next step — a decision point, not picked unilaterally

The next cycle needs to leave the spectral family. Candidates, not
decided here:

1. **Structural/combinatorial restrictions beyond degree and codegree**
   — e.g. counting arguments using triangle/`K_4` *distributions* (not
   just counts), or dependent-random-choice-style arguments, neither
   tried in this program.
2. **A literature check** (narrowly scoped, unlike cycle 9's survey)
   for whether any published technique *other* than spectral methods
   and Angeltveit-McKay's gluing has been applied to small-Ramsey upper
   bounds — e.g. algebraic/design-theoretic methods, or entropy-based
   counting (Shearer's lemma and its relatives).
3. **Accept this program has reached its practical limit** at the
   current level of established tooling and resources, and report that
   plainly rather than manufacture a new framework without a clear
   reason to expect it to fare differently.
