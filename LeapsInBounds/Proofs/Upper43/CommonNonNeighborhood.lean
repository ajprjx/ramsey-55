import LeapsInBounds.Proofs.Upper43.H3Discharge

/-!
# Common non-neighborhoods of non-edges are independent-triple-free

Part of the spectral investigation (`research/research_log/0005-*.md`,
Workstream B). Discovered while deriving the exact `tr(A^4)` identity and
looking for codegree bounds on **non**-adjacent pairs to complement the
existing edge-codegree bound (`CommonNeighborhood.lean`).

**The dual fact:** apply `cliqueFree_commonNeighborhood` to `Gᶜ` instead of
`G`. For non-adjacent `a,b` in `G` (i.e. `a,b` adjacent in `Gᶜ`), the common
`Gᶜ`-neighborhood — which is exactly the common `G`-*non*-neighborhood,
`{x | ¬G.Adj a x} ∩ {x | ¬G.Adj b x}` minus `{a,b}` — has no `Gᶜ`-triangle,
i.e. no 3 vertices pairwise non-adjacent in `G`: no independent triple.
Unconditionally on `H3` (now discharged, `H3Discharge.lean`): size `≤ 13`.

Confirmed against all 142,290 non-adjacent pairs of the 328 known
`(5,5,42)`-graphs: **zero** violations, maximum exactly 13 (tight, same as
the edge case). See `research/data/spectral_explore.py`.

**Used for:** an attempted (and, reported honestly, unsuccessful) coupling
with the 4th spectral moment — see the research log. The lemma itself is
true and proved regardless of whether that coupling worked.
-/

namespace LeapsInBounds.Proofs.Upper43

open SimpleGraph

variable {α : Type*} {G : SimpleGraph α}

/-- **Unconditional.** For non-adjacent `a,b` in a `(5,5)`-free graph, the
common non-neighborhood has no independent triple (3 pairwise non-adjacent
vertices, all non-adjacent to both `a` and `b`). -/
theorem indepSetFree_commonNonNeighborhood (h5c : Gᶜ.CliqueFree 5) {a b : α}
    (hab : ¬ G.Adj a b) (hne : a ≠ b) :
    (Gᶜ.induce (Gᶜ.neighborSet a ∩ Gᶜ.neighborSet b)).CliqueFree 3 :=
  cliqueFree_commonNeighborhood h5c ((G.compl_adj a b).2 ⟨hne, hab⟩)

/-- **Unconditional.** The complement side: the common non-neighborhood has
no `K_5` (hence no 5 of anything forbidden), trivially inherited from `G`
having none anywhere. -/
theorem cliqueFree_compl_commonNonNeighborhood (h5 : G.CliqueFree 5) (a b : α) :
    (Gᶜ.induce (Gᶜ.neighborSet a ∩ Gᶜ.neighborSet b))ᶜ.CliqueFree 5 := by
  have := cliqueFree_compl_commonNeighborhood (G := Gᶜ) (by rwa [compl_compl]) a b
  simpa using this

/-- **Unconditional** (`H3` is discharged — see `H3Discharge.lean`). For
non-adjacent `a,b` in a `(5,5)`-free graph, `|nonN(a) ∩ nonN(b)| ≤ 13` —
confirmed tight against real data (maximum observed: exactly 13), the exact
dual of `card_commonNeighborhood_le_13'` for edges. -/
theorem card_commonNonNeighborhood_le_13 [Fintype α] [DecidableEq α] [DecidableRel G.Adj]
    (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5) {a b : α}
    (hab : ¬ G.Adj a b) (hne : a ≠ b) :
    Fintype.card ↥(Gᶜ.neighborSet a ∩ Gᶜ.neighborSet b) ≤ 13 := by
  classical
  have h1 := indepSetFree_commonNonNeighborhood h5c hab hne
  have h2 := cliqueFree_compl_commonNonNeighborhood h5 a b
  have h3 := card_lt_of_cliqueFree upperBound_three_five h1 h2
  omega

end LeapsInBounds.Proofs.Upper43
