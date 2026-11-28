# Campaign hypotheses: triangle/K4 distributions

## H-T1 — Triangle-extension codegree bound and its K4 consequence

1. **ID:** H-T1.
2. **Statement:** For every triangle `{v,x,y}` of a `(5,5)`-free graph `G`,
   `|N(v)∩N(x)∩N(y)| ≤ 4`. Consequently (summing over all triangles, each
   `K4` counted once per its 4 triangular faces): `4·K4(G) =
   Σ_{triangles T} |∩_{u∈T}N(u)| ≤ 4·Triangles(G)`, i.e. **`K4(G) ≤
   Triangles(G)`**.
3. **Assumptions and graph order:** unconditional — only `G.CliqueFree 5`
   and `Gᶜ.CliqueFree 5`, any finite `α`. No `C1`, no `R(4,5)≤25` (H1), no
   regularity. (The degree bound in `Basic.lean` *does* need H1; this does
   not.)
4. **Derivation:** three applications of `CliqueFreeOn.of_succ` (the same
   machinery `Basic.lean`/`CommonNeighborhood.lean` use once/twice,
   applied a third time) show the triple intersection is `CliqueFreeOn`
   at `n=2`, i.e. has no edge at all — literally independent. Combined
   with `Gᶜ.CliqueFree 5` (global), size `≤4`. The `K4(G)≤Triangles(G)`
   identity is a direct double-count: each `K4` has 4 triangular faces,
   and the common-neighbor set of each face is exactly the set of
   vertices that extend that face back to the same `K4` (plus possibly
   other `K4`s sharing that face).
5. **Known-literature overlap:** the local bound is the natural next
   member of a family already in this repo (`k=1`: `Basic.lean`; `k=2`:
   `CommonNeighborhood.lean`); not claimed as a new theorem. Checked
   directly (not secondhand) against McKay & Radziszowski 1997 ("Subgraph
   counting identities and Ramsey numbers," JCTB 69): their Table IV does
   compute triangle-count bounds for `(4,5,n,e)`-graphs — but **only for
   `n=23,24`**, built specifically for their own `R(4,6)≤41` argument
   (Theorem 5.1), not for the `n=17..24` range this problem needs. No
   broader survey conducted, per instruction.
6. **Lemma needed to establish it:** `cliqueFree_tripleCommonNeighborhood`,
   `card_tripleCommonNeighborhood_le_4` — proved, Lean-checked,
   `[propext, Classical.choice, Quot.sound]` only
   (`Upper43/TripleCommonNeighborhood.lean`).
7. **Precise contradiction it could produce:** if a lower bound
   `K4(G) ≥ L` and the identity's upper bound `K4(G) ≤ Triangles(G) =
   (1/3)Σ_v e(N(v))` (exact, cycle 4) ever gave `L >
   (1/3)Σ_v e_max(4,5,d(v))` for every achievable degree sequence, that
   would be a genuine contradiction.
8. **Cheapest falsification test:** check the bound exactly on the real
   42-vertex catalogue (cheap: `run_campaign.py`).

**Computational result:** ran exactly (no sampling) on all 328 catalogue
graphs, all 435,797 triangles. Bound holds with **zero violations**, and
is **tight** — maximum observed is exactly 4 on every single graph (not a
loose inequality). The identity `4·K4(G) = Σ_{triangles}|triple common
nbhd|` confirmed exactly via two independent code paths (assertion in
`run_campaign.py`, never failed). `K4(G)/Triangles(G)` ranges **0.837 to
0.896** across the catalogue — comfortably below the `1.0` a contradiction
via this route would need.

**Verdict: NO-GO — missing tool, not a numerical near-miss.** The needed
lower bound `L` on `K4(G)` (equivalently, on `Σ_v T(G[N(v)])`, the
triangle count *within* each neighborhood) does not exist in the
literature at `d=18..24` (only `d=23,24` is computed, by McKay-
Radziszowski, for a different theorem), and cannot be derived from
generic principles: Goodman's classical triangle-count lower bound
(`T(H) ≥ e(4e-n²)/3n`) is **vacuous** at this density — `N(v)` sits at
roughly half-density (`e(N(v))` close to `d(v)²/4`), which is exactly
where Goodman's bound gives `0`, since bipartite graphs achieve the same
edge count with zero triangles. A genuine lower bound would need the same
kind of dedicated extremal-graph computation McKay-Radziszowski did for
`n=23,24` specifically — out of this cycle's scope (no large enumeration),
and not available for `d=18..22` anywhere found. Real-data confirmation
that the ratio sits at `0.84-0.90`, not close to `1`, suggests this route
would likely fail even with such a bound in hand, though this is
empirical about `n=42`, not proof about `n=43`.

**What is kept:** the local lemma (`card_tripleCommonNeighborhood_le_4`)
is unconditional, true, Lean-checked, and a genuine (if modest and
disclosed-as-derivative) addition — kept in `PROOF_STATE.md`'s proved
list. The global combination is closed as a no-go, with a sharper
articulation of *why* than this program's spectral no-gos: naming a
concrete, checkable missing fact (triangle-count lower bounds for
`(4,5,d)`-graphs, `d=18..22`) rather than "no further ideas."

## H-T2 — Per-vertex triangle-count variance refinement

**Statement (gated, not developed):** instead of H-T1's uniform sum
bound, exploit the *distribution* of `T(G[N(v)])` across vertices (e.g. a
convexity/variance argument) to get a sharper global bound than the flat
sum.

**Gate check:** the missing ingredient is identical to H-T1's — a
per-`(d,e)` lower bound on `T(G[N(v)])`. Redistributing a quantity that
has no known lower bound at any of its inputs cannot produce one through
variance alone; this is the same mechanism, not a new one.

**Verdict: REJECTED at the gate — no new mechanism**, per the instruction
not to rediscover a closed idea without one. Not developed further.

## H-T3 — Triple intersections over non-triangles (cherries)

**Statement (gated, not developed):** for `v` adjacent to both `x` and
`y`, but `x,y` non-adjacent (a path, not a triangle), does
`N(v)∩N(x)∩N(y)` admit a useful bound distinct from the known edge
bound?

**Gate check:** `CliqueFreeOn.of_succ`'s third application (the step that
gave H-T1 its `CliqueFree 2`, i.e. independent-set, conclusion) requires
`y ∈ N(v)∩N(x)`, i.e. needs `x~y` — exactly the edge this case lacks. Without
it, the telescoping stops one step early: all that's available is
`N(v)∩N(x)∩N(y) ⊆ N(v)∩N(x)`, already bounded by the existing, unconditional
edge-codegree lemma (`≤13`, cycle 4) via trivial subset inclusion. No new
bound, no new mechanism.

**Verdict: REJECTED at the gate — reduces to an existing bound by trivial
inclusion.** Not developed further.
