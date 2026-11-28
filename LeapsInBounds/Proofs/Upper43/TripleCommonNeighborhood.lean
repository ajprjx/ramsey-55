import LeapsInBounds.Proofs.Upper43.CommonNeighborhood

/-!
# Triple common neighborhoods of triangles

Part of the research program toward `R(5,5) ≤ 43`
(`research/campaigns/triangle-k4-distributions/REPORT.md`). This extends
the existing pattern one step further: `Basic.lean` restricts at a single
vertex (`k=1`: `N(v)` is `(4,5)`-free), `CommonNeighborhood.lean` restricts
at an edge (`k=2`: `N(a)∩N(b)` is triangle-free for adjacent `a,b`). Here we
go to `k=3`: for a *triangle* `{v,x,y}`, the triple common neighborhood
`N(v)∩N(x)∩N(y)` has no edge at all — it is literally an independent set.

**Disclosure:** this is the natural next member of a family already present
in this repository, not a surprising new theorem; the general pattern (a
`k`-clique's common neighborhood has clique number `≤ 4-k` in a `(5,5)`-free
graph) follows the same `CliqueFreeOn.of_succ` induction used for `k=1,2`
already. It has **not** been formalized or used numerically in this program
before this cycle. A literature-overlap check (McKay & Radziszowski 1997,
"Subgraph counting identities and Ramsey numbers," JCTB 69, Table IV) found
they compute triangle-count bounds for `(4,5,n,e)`-graphs only at `n=23,24`
(for their own `R(4,6)≤41` argument) — not the `n=18..24` range this problem
needs — so the natural global use of this lemma (bounding the K4 count of a
hypothetical `(5,5,43)`-graph via `4·K4(G) = Σ_{triangles}|N(v)∩N(x)∩N(y)|
≤ 4·Triangles(G)`) has no counterpart lower bound available to combine
against; see the campaign report for the full account, including real-data
confirmation that the bound (`≤4`) is tight (achieved exactly on every graph
in the 328-graph catalogue) and that `K4(G)/Triangles(G) ≈ 0.84-0.90` on
real data, comfortably below the `1` a contradiction would need.
-/

namespace LeapsInBounds.Proofs.Upper43

open Finset SimpleGraph

variable {α : Type*} {G : SimpleGraph α}

/-- **Unconditional.** For a triangle `{v,x,y}` in a `(5,5)`-free graph, the
triple common neighborhood `N(v)∩N(x)∩N(y)` has no edge: induced-`CliqueFree
2`, i.e. literally an independent set. Three applications of `of_succ`
(cycle 4/5's lemmas use one and two respectively). -/
theorem cliqueFree_tripleCommonNeighborhood (h5 : G.CliqueFree 5)
    {v x y : α} (hvx : G.Adj v x) (hvy : G.Adj v y) (hxy : G.Adj x y) :
    (G.induce (G.neighborSet v ∩ G.neighborSet x ∩ G.neighborSet y)).CliqueFree 2 := by
  have h1 : G.CliqueFreeOn Set.univ 5 := h5.cliqueFreeOn
  have h2 := CliqueFreeOn.of_succ (G := G) h1 (Set.mem_univ v)
  rw [Set.univ_inter] at h2
  have h3 := CliqueFreeOn.of_succ (G := G) h2 ((G.mem_neighborSet v x).2 hvx)
  have h4 := CliqueFreeOn.of_succ (G := G) h3
    (Set.mem_inter ((G.mem_neighborSet v y).2 hvy) ((G.mem_neighborSet x y).2 hxy))
  exact (cliqueFree_induce_iff (G := G) _ 2).2 h4

/-- **Unconditional**, the complement side: the triple common neighborhood
also has no independent 5-set, inherited trivially from `Gᶜ.CliqueFree 5`
holding everywhere in `G`. -/
theorem cliqueFree_compl_tripleCommonNeighborhood (h5c : Gᶜ.CliqueFree 5)
    (v x y : α) :
    (G.induce (G.neighborSet v ∩ G.neighborSet x ∩ G.neighborSet y))ᶜ.CliqueFree 5 := by
  have hcommute : (G.induce (G.neighborSet v ∩ G.neighborSet x ∩ G.neighborSet y))ᶜ =
      Gᶜ.induce (G.neighborSet v ∩ G.neighborSet x ∩ G.neighborSet y) := by
    ext a b
    simp only [compl_adj, induce_adj, Ne, Subtype.ext_iff]
  rw [hcommute]
  exact (cliqueFree_induce_iff (G := Gᶜ) _ 5).2 h5c.cliqueFreeOn

/-- Trivial fact, proved directly (no porting needed, unlike `R(3,5)≤14`):
a graph on `≥5` vertices with no edge at all has an independent 5-set. This
is exactly `Ramsey.UpperBound 2 5 5`. -/
theorem upperBound_two_five : Ramsey.UpperBound 2 5 5 := by
  intro H
  by_cases h : H.CliqueFree 2
  · right
    rw [SimpleGraph.cliqueFree_two] at h
    subst h
    intro hc
    refine hc Finset.univ ⟨fun a _ b _ hab => ?_, by simp⟩
    rw [SimpleGraph.compl_adj]
    exact ⟨hab, by simp⟩
  · exact Or.inl h

/-- **Unconditional.** For a triangle `{v,x,y}` of a `(5,5)`-free graph,
`|N(v)∩N(x)∩N(y)| ≤ 4` — strictly sharper than the generic edge-codegree
bound `≤13` (cycle 4), but only valid for the triple intersection, not every
pair. Confirmed tight on real data: see campaign report. -/
theorem card_tripleCommonNeighborhood_le_4 [Fintype α] [DecidableEq α]
    [DecidableRel G.Adj] (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5)
    {v x y : α} (hvx : G.Adj v x) (hvy : G.Adj v y) (hxy : G.Adj x y) :
    Fintype.card ↥(G.neighborSet v ∩ G.neighborSet x ∩ G.neighborSet y) ≤ 4 := by
  classical
  have h1 := cliqueFree_tripleCommonNeighborhood h5 hvx hvy hxy
  have h2 := cliqueFree_compl_tripleCommonNeighborhood h5c v x y
  have h3 := card_lt_of_cliqueFree upperBound_two_five h1 h2
  omega

end LeapsInBounds.Proofs.Upper43

#print axioms LeapsInBounds.Proofs.Upper43.cliqueFree_tripleCommonNeighborhood
#print axioms LeapsInBounds.Proofs.Upper43.upperBound_two_five
#print axioms LeapsInBounds.Proofs.Upper43.card_tripleCommonNeighborhood_le_4
