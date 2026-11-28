import LeapsInBounds.Proofs.Upper43.Basic

/-!
# Common neighborhoods of edges are triangle-free

Part of the research program toward `R(5,5) ≤ 43` (see
`research/PROOF_STATE.md`, `research/conjectures/
common-neighborhood-triangle-count.md`). Investigated per the user's
explicit request to combine degree, triangle-count, and pairwise
common-neighborhood constraints.

**Disclosure up front:** the local fact proved here —
for an edge `{a,b}` of a `(5,5)`-free graph, `N(a) ∩ N(b)` is triangle-free
— is **not new**. It is the same `K ∈ R(3,5,d)` building block that
Angeltveit & McKay's gluing method is built on (their 2024 paper,
Section 1: "neighbourhoods intersect in some subgraph `K ∈ R(3,5,d)`").
It is proved here, independently and unconditionally, because it composes
cleanly with this repository's existing `CliqueFreeOn.of_succ`-based
machinery from `Basic.lean` — not because it is a novel discovery. See
the conjecture file for an honest account of what *was* attempted beyond
this local fact (a pure global counting argument, not gluing) and why it
did not go anywhere.

Confirmed against real data before formalizing: across all 140,118 edges
of the 328 known `(5,5,42)`-graphs, the common neighborhood of every edge
is triangle-free with no exceptions, and its size ranges exactly `[6,13]`
— matching the `≤ 13` bound derived below from `R(3,5) ≤ 14` exactly, with
13 actually achieved. See `research/data/common_nbhd_check.py`.
-/

namespace LeapsInBounds.Proofs.Upper43

open Finset SimpleGraph

variable {α : Type*} {G : SimpleGraph α}

/-- **Unconditional.** In a `(5,5)`-free graph, the common neighborhood of
any edge is triangle-free: the standard `K ∈ R(3,5,d)` fact underlying the
Angeltveit–McKay gluing method (see module docstring), reproved here from
scratch using only this repository's existing neighborhood-restriction
machinery (two applications of `CliqueFreeOn.of_succ`, not gluing). -/
theorem cliqueFree_commonNeighborhood (h5 : G.CliqueFree 5) {a b : α}
    (hab : G.Adj a b) :
    (G.induce (G.neighborSet a ∩ G.neighborSet b)).CliqueFree 3 := by
  have h1 : G.CliqueFreeOn Set.univ 5 := h5.cliqueFreeOn
  have h2 := CliqueFreeOn.of_succ (G := G) h1 (Set.mem_univ a)
  rw [Set.univ_inter] at h2
  have h3 := CliqueFreeOn.of_succ (G := G) h2 ((G.mem_neighborSet a b).2 hab)
  exact (cliqueFree_induce_iff (G := G) (G.neighborSet a ∩ G.neighborSet b) 3).2 h3

/-- **Unconditional.** The complement side, trivial restriction (no size
reduction needed, unlike the clique-free side): the common neighborhood of
any pair has no independent 5-set, since `G` has none anywhere. -/
theorem cliqueFree_compl_commonNeighborhood (h5c : Gᶜ.CliqueFree 5) (a b : α) :
    (G.induce (G.neighborSet a ∩ G.neighborSet b))ᶜ.CliqueFree 5 := by
  have hcommute : (G.induce (G.neighborSet a ∩ G.neighborSet b))ᶜ =
      Gᶜ.induce (G.neighborSet a ∩ G.neighborSet b) := by
    ext x y
    simp only [compl_adj, induce_adj, Ne, Subtype.ext_iff]
  rw [hcommute]
  exact (cliqueFree_induce_iff (G := Gᶜ) (G.neighborSet a ∩ G.neighborSet b) 5).2
    h5c.cliqueFreeOn

/-- **Conditional on `Ramsey.UpperBound 3 5 14`** (i.e. `R(3,5) ≤ 14` — unlike
`R(4,5) ≤ 25` in `Basic.lean`, this fact is *already fully formalized in
Lean* elsewhere: FormalCommons/ramsey, `Ramsey/SmallRamsey/R35.lean` and
`R35Lower.lean`, closed as complete 2026-11-18, no `sorry`, standard three
axioms only — not yet imported as a dependency of this repository, tracked
honestly in `research/HYPOTHESES.md` H3 rather than re-proved here).
If `R(3,5) ≤ 14`, every edge's common neighborhood has at most 13
vertices — confirmed tight against real data (maximum observed: exactly
13). -/
theorem card_commonNeighborhood_le_13 [Fintype α] [DecidableEq α] [DecidableRel G.Adj]
    (hub35 : Ramsey.UpperBound 3 5 14)
    (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5) {a b : α} (hab : G.Adj a b) :
    Fintype.card ↥(G.neighborSet a ∩ G.neighborSet b) ≤ 13 := by
  classical
  have h1 := cliqueFree_commonNeighborhood h5 hab
  have h2 := cliqueFree_compl_commonNeighborhood h5c a b
  have h3 := card_lt_of_cliqueFree hub35 h1 h2
  omega

end LeapsInBounds.Proofs.Upper43

#print axioms LeapsInBounds.Proofs.Upper43.cliqueFree_commonNeighborhood
#print axioms LeapsInBounds.Proofs.Upper43.card_commonNeighborhood_le_13
