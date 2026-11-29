**Correction (cycle 14):** §4's byproduct identity (`Σ_v[...]=0`)
wrongly assumed non-neighborhoods are `K4`-free. They are not — only
independent-4-set-free (checked directly against `Basic.lean`). See
`research_log/0014-theorem22-m4-cycle1.md` for the correction and the
new bound derived from fixing it.

# Research log 0013 — McKay–Radziszowski Conjecture 1

**Starting commit:** `424a554`. Narrowly scoped investigation per
explicit task; no LP, no motif-catalogue expansion, no SAT; spectral and
H1-formalization avenues not reopened.

## 1. Phase 1 — recovering the exact statement

Read McKay & Radziszowski 1997 directly (already had the text locally
from cycle 11's literature fetch — reused, not re-fetched, per "avoid
repeated work"). Conjecture 1 (verbatim, `s(J,G)`=induced-subgraph
count, `G_v^+=G[N(v)]`, `G_v^- = G[V∖N(v)∖{v}]`): `Σ_v (p1(G_v^+) +
p2(G_v^-) + p3(G_v^+,G_v^-)) = 0`, with `p1,p2,p3` exact polynomials in
`s(K1,·), s(K2,·), s(K3,·), s(C4,·), s(K_{1,3},·), s(P4,·), s(P3,·),
s(T_{3,1},·), s(T_{3,2},·)`. Full transcription in
`research/campaigns/mr-conjecture-1/REPORT.md`.

## 2. Phase 2 — the conjecture is already proven

Cycle 11 had already fetched Engström's paper (arXiv:1002.4304) for an
unrelated reason (its title mentions "subgraph counting conjecture")
without reading its actual content. Reading it properly this cycle:
**it is exactly a complete proof of Conjecture 1**, via a general
theorem (his Theorem 2.18) reducing any such neighborhood-indexed sum
to a polynomial in global graph invariants, checked by hand and
independently by computer algebra. This settles Phase 2's central
question outright: proven, not open, not merely empirically supported.

Independently re-derived (from the paper's own Lemma 2.1/2.2, both
transcribed and understood, not taken on faith) the `m=4` case of the
already-proven **Theorem 2.2** as a calibration exercise — matched the
paper's general closed form term-by-term, and confirmed exactly against
all 1252 graphs on `≤7` vertices.

## 3. Phase 3 — computational diagnostics (exact)

`research/campaigns/mr-conjecture-1/check_conjecture1.py`: from-scratch
exact induced-subgraph counting (single combined pass per vertex-set,
classified by edge-count/degree-sequence — not relying on networkx's
own clique machinery for the counts themselves, only for graph
representation/enumeration). Results (`results.json`):

| Check | Graphs | Violations |
|---|---|---:|
| Exhaustive, all graphs `≤7` vertices (`graph_atlas_g`) | 1252 | 0 |
| Random `G(n,p)`, `n∈{10,15,20,30}` | 60 | 0 |
| Real 42-vertex catalogue + complements | 656 | 0 |

Zero violations throughout, 1968 graphs total. Diagnostic only, per
instruction — not treated as the proof.

## 4. Phase 4 — Ramsey relevance

Both `G_v^+` and `G_v^-` are unconditionally `K4`-free (cycle 1,
`Basic.lean` — no H1 needed for this specific fact). Checked every term
of `p1,p2,p3`: **none vanishes** — Conjecture 1 has no `s(K4,·)` term
anywhere, so `K4`-freeness doesn't simplify it. By contrast, Theorem
2.2's `m=4` identity (already proven, not conjectural) *does* have
`s(K4,G_v^+)` and `s(K4,G_v^-)` terms on both sides, and **both vanish**
unconditionally, collapsing to:
```
Σ_v [(n/4-d(v)+2)·s(K3,G_v^+) + (1/2)s(T_{3,1},G_v^+) + (4/3)s(T_{3,2},G_v^+)] = 0
```
a clean, new (to this program), unconditional identity — a byproduct of
this investigation, not of Conjecture 1 itself.

**Independence check:** used the authors' own Lemma 2.3 (every
degree-`≤6` *separable* identity is a linear combination of Theorem
2.2's family) to argue rigorously, not just by inspection, that
Conjecture 1 — which has a genuine `p3` cross term and internal
products/squares — cannot be such a combination. Genuinely independent,
confirmed from the primary source's own classification result.

**Combining them:** only re-expresses one shared motif-sum; every other
term in Conjecture 1 (`C4, K_{1,3}, P4, P3, K2` counts and their
products, in both neighborhoods) has no known extremal bound for
`(4,5,d)`-graphs — a larger version of cycle 11's already-identified
literature gap, now across six motif families instead of one. No
numerical contradiction obtained; no structural case eliminated.

## 5. Decision: close Conjecture 1 as a direction; flag the byproduct

Matches the task's own stated possible outcome: a true, independently
re-verified identity that does not supply new leverage once specialized,
reported plainly rather than forced into a result it doesn't support.
The one concrete new output — the Theorem 2.2 `m=4` byproduct identity
above — is flagged for a future, separately gated cycle, not developed
further here (its own exploitation would need bounds on `T(G[N(v)])`
and `diamond`/`paw` counts per neighborhood, the same missing-literature
problem cycle 11 already identified for triangles, now needing two more
motif families). See `research/campaigns/mr-conjecture-1/REPORT.md` for
the full Phase 1-5 writeup.
