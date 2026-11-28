# Edge common-neighborhoods, triangle counts, and a checked dead end

**Status: the local lemma is proved (unconditionally); the global
counting combination attempted on top of it is a checked negative
result, not a path forward.** Filed per the explicit request to combine
degree, triangle-count, and common-neighborhood constraints, test against
real data, and report "a proof or counterexample" either way — this
cycle's finding is on the "ruled out, honestly" side for the global
combination, and "proved, but not novel" for the local lemma.

## The candidate structural lemma

> For every edge `{a,b}` of a `(5,5)`-free graph, the common neighborhood
> `N(a) ∩ N(b)` is triangle-free. Consequently, if `R(3,5) ≤ 14`,
> `|N(a) ∩ N(b)| ≤ 13`.

**Proof** (see `Upper43/CommonNeighborhood.lean`,
`cliqueFree_commonNeighborhood`, `card_commonNeighborhood_le_13` — both
Lean-checked, no `sorry`, standard three axioms only): if `N(a) ∩ N(b)`
contained a triangle `{x,y,z}`, then `{a,b,x,y,z}` would be 5 pairwise
distinct, pairwise adjacent vertices (`a~b` given; `a,b` each adjacent to
`x,y,z` by membership in both neighborhoods; `x,y,z` pairwise adjacent by
assumption) — a `K_5`, contradiction. The size bound follows from
`R(3,5) ≤ 14` applied to the triangle-free, independent-5-free (trivially
inherited) common neighborhood.

## Disclosure: this is not a new discovery

This exact fact — Angeltveit & McKay call it `K ∈ R(3,5,d)` — is a core
building block of their gluing method (2024 paper, Section 1: picking an
edge `a,b`, "`K = G_a^+ ∩ H_b^+`... `K ∈ R(3,5,d)` for `d ≤ 11`" in the
48-bound case). I'm not presenting the local fact as novel. It's proved
here independently (two applications of this repository's own
`CliqueFreeOn.of_succ` machinery, not borrowed from their paper) because
it composes cleanly with existing `Basic.lean` infrastructure, and because
testing *a different use of it* (below) was the actual point of this
cycle.

**One real finding in the local lemma itself:** real data confirms the
bound is `≤ 13` (from the general `R(3,5)=14`), achieved exactly at `13`
across 140,118 real edges, not `≤ 11` as Angeltveit–McKay state for their
specific degree-24 case ("requires a proof, see [1]" — a sharper,
specialized argument I have not verified). The generic `≤13` and their
specialized `≤11` are consistent (11 < 13); I have not reproduced their
sharper constant.

## The attempted non-gluing use: a global triangle-counting cross-check

Idea: combine the triangle-counting identity
`3·Triangles(G) = Σ_{edges ab} |N(a)∩N(b)|` with the `≤13` (or
Angeltveit-McKay's `≤11`) bound to get a global **upper** bound on
triangles, and separately a global **lower** bound on triangles from the
`(4,5)`-extremal edge-count data already used for the degree bound
(`Triangles(G) = (1/3)Σ_v e(N(v)) ≥ (1/3)Σ_v e_min(4,5,d(v))`, since each
`N(v)` is `(4,5)`-free). If the lower bound ever exceeded the upper bound
for some achievable degree sequence, that would be a genuine, non-gluing
contradiction.

**Computed exhaustively, not spot-checked:** per-degree,
`f(d) = e_min(4,5,d) - (K/2)·d` for `K ∈ {11, 13}` and `d = 17..24`
(table in the commit; using Angeltveit-McKay's Table 1 exact values for
`e_min(4,5,d)`):

- `K=13`: `f(d)` ranges from `-69.5` (d=17) to `-40.0` (d=24). Always
  negative.
- `K=11` (their sharper, unverified-by-me constant): `f(d)` ranges from
  `-52.5` to `-16.0`. **Still always negative**, even at the single most
  favorable degree value.

Since `Σ_v f(d(v))` over 43 (or 42) vertices is a sum of 42-43 negative
terms, it cannot reach zero regardless of the actual degree sequence —
**no contradiction exists in this combination, for any achievable degree
sequence, with either constant.** This was checked precisely (not
approximately) across the entire relevant range, including the
`C1`-tightened `[19,22]` range (which makes the gap *worse*, not better,
since it excludes `d=23,24`, the least-negative values).

**Conclusion: this specific global combination is a dead end.** It is a
different method from gluing (pure counting, no pointed-graph database,
no edge-filling search, no SAT — satisfying "do not launch large SAT
searches"), but it does not produce a contradiction, and the gap (40+
units per vertex even at best) is large enough that no small refinement
of the input bounds would plausibly close it. A real improvement would
need either a fundamentally tighter triangle *lower* bound (not from
generic `(4,5)`-extremal data) or a fundamentally tighter common-
neighborhood *upper* bound (reproducing Angeltveit-McKay's `d≤11`
specialization, or better) — both open.

## How this could still improve the upper bound (honest assessment)

Not via the global combination above — that's closed off. The *local*
lemma itself is already exactly as useful as it is in the literature: it's
one of the two or three facts Angeltveit-McKay's actual successful
46-bound rests on. Having it formalized and Lean-checked here doesn't
advance the mathematics, but it is a real, reusable, verified building
block if this repository ever attempts to formalize a piece of their
actual gluing argument (which would be a much larger undertaking, and is
not what was attempted this cycle, per the "no large SAT searches"
instruction).

## Supporting data

`research/data/common_nbhd_check.py`, run against all 328 real graphs
(`r55_42some.g6`):
- 140,118 edges checked: **0** have a triangle in their common
  neighborhood (confirms the lemma with no exceptions).
- Common-neighborhood size over edges: range exactly `[6,13]`, mean 9.33.
- Triangle-counting identity (`3·Triangles = Σ_edges |common|`) confirmed
  exactly on 5 sampled real graphs.
- Spot check on non-edges (1 graph): common neighborhoods there reach size
  14 (looser, as expected — the triangle-free restriction is edge-specific)
  and, as expected, never contain a `K_4` (inherited trivially from the
  single-vertex `(4,5)`-freeness already used for the degree bound, so no
  new information there).
