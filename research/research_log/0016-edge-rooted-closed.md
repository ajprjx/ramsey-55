# Research log 0016 — edge-rooted structural restrictions (cycle 1, closed)

**Starting commit:** `cbb7411`. Full write-up:
`research/campaigns/edge-rooted/REPORT.md`.

## Phase 0

The cycle-2 certificate is correct. `a_T+b_T+c_T=19=d−3` is the budget
constraint, and the bound is the weighted `(1/2)b_T+(2/3)c_T=11=d/2`.
Recomputed from scratch, along with the paw/diamond accounting
(`p=Σb_T`, `2q=Σc_T`). The confusion traces to my cycle-2 chat summary,
which left out the weights. Clarification added to `0015`.

## Findings

- **Prior art, found before any new math:** `0002` already records that
  Angeltveit–McKay's `R(5,5)≤46` proof is built on exactly this
  decomposition (edge, two neighborhoods, overlap, remainder) and SAT-glues
  the cross edges.
- **Characterization lemma (proved):** for an edge `uv`, `G` is `(5,5)`-free
  iff `G−{u,v}` is `(5,5)`-free and `A∪C`, `B∪C` are `K4`-free, `C` is
  `K3`-free, and `α(A∪D)`, `α(B∪D)≤3`. Consequence: `A–B` and `C–D` are
  the only pairs of regions outside every single neighborhood or
  non-neighborhood of `u` and `v`, and their adjacency is constrained only
  by `G−{u,v}` itself.
- All region bounds (`|C|≤13`, `|A|,|B|≤17`, `|D|≤24`) reduce to
  single-vertex facts. The candidate joint constraints are either direct
  instances of the hypothesis or already item 4.
- **Exact identities:** `Σ_uv e(A,B)=4·#induced C4` and
  `Σ_uv e(C,D)=#paws`. Aggregating the cross edges therefore lands in the
  closed subgraph-counting framework.
- Catalogue (656 graphs, 282,408 edges): 0 condition violations; the
  `|C|≤13` bound is tight; cross densities are between 0.26 and 0.63
  (a regularity, not a theorem).

## Decision

Closed. No case was eliminated, and the remaining gap is exactly the
gluing problem. No follow-up cycle.
