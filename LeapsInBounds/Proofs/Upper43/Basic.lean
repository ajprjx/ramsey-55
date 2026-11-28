import LeapsInBounds.Statements.Ramsey
import Mathlib.Data.Fintype.EquivFin

/-!
# Local structure of hypothetical (5,5,43)-graphs

Part of the research program toward `R(5,5) ≤ 43` (branch `research/upper-43`;
see `research/PROOF_STATE.md` for the honest status of the whole program —
this file alone does **not** get close to that goal).

This file proves, **unconditionally** (no `sorry`, no extra axioms, no
`native_decide`), the standard neighborhood-restriction lemma that every
published approach to upper bounds on `R(5,5)` starts from: if `G` has no
`K_5` and no independent 5-set, then for every vertex `v`, the induced graph
on `N(v)` has no `K_4` and no independent 5-set (i.e. it is "(4,5)-free"),
and the induced graph on the non-neighborhood of `v` is "(5,4)-free".

It then derives the degree bound `18 ≤ d(v) ≤ 24`, but **only conditionally**
on an explicit hypothesis `Ramsey.UpperBound 4 5 25` — i.e. "every graph on
25 vertices has a `K_4` or an independent 5-set", the hard direction of
`R(4,5) = 25` (McKay–Radziszowski 1995). That fact has **no Lean proof
anywhere** as of this writing: the only formalization attempt
(`google-deepmind/formal-conjectures`, `FormalConjectures/Wikipedia/
RamseyNumbers.lean`) states it as `theorem ramsey_number_four_five :
R(4,5) = 25 := by sorry`, and the only genuine machine check is Gauthier &
Brown's HOL4 proof (arXiv:2404.01761), a different proof assistant, itself
trusting an external SAT solver. See `research/HYPOTHESES.md`.

The degree-bound theorems below take this fact as an explicit **argument**,
not a hidden global axiom, so the conditional nature is visible in every
call site and in `#print axioms`.
-/

namespace LeapsInBounds.Proofs.Upper43

open Finset SimpleGraph

section Structural

variable {α : Type*} {G : SimpleGraph α}

/-- **Unconditional.** If `G` has no `K_(r+1)` and `Gᶜ` has no `K_s` (i.e. `G`
has no independent `s`-set), then for every vertex `v`, the graph induced on
`N(v)` has no `K_r` and its complement (within `N(v)`) has no `K_s`. -/
theorem cliqueFree_neighborhood {r s : ℕ} (hr : G.CliqueFree (r + 1))
    (hs : Gᶜ.CliqueFree s) (v : α) :
    (G.induce (G.neighborSet v)).CliqueFree r ∧
      (G.induce (G.neighborSet v))ᶜ.CliqueFree s := by
  classical
  refine ⟨?_, ?_⟩
  · -- a K_r inside N(v), plus v itself, would be a K_(r+1) in G.
    have h1 : G.CliqueFreeOn Set.univ (r + 1) := hr.cliqueFreeOn
    have h2 := CliqueFreeOn.of_succ (G := G) h1 (Set.mem_univ v)
    rw [Set.univ_inter] at h2
    exact (cliqueFree_induce_iff (G := G) (G.neighborSet v) r).2 h2
  · -- independence within N(v) is independence in G: no extra reduction needed.
    have hcommute : (G.induce (G.neighborSet v))ᶜ = Gᶜ.induce (G.neighborSet v) := by
      ext a b
      simp only [compl_adj, induce_adj, Ne, Subtype.ext_iff]
    rw [hcommute]
    exact (cliqueFree_induce_iff (G := Gᶜ) (G.neighborSet v) s).2 hs.cliqueFreeOn

/-- **Unconditional**, restated for the complement graph: the induced graph
on the *non*-neighborhood of `v` (i.e. `Gᶜ.neighborSet v`) has no independent
`r`-set and no `K_s`. This is `cliqueFree_neighborhood` applied to `Gᶜ`. -/
theorem cliqueFree_nonNeighborhood {r s : ℕ} (hr : G.CliqueFree r)
    (hs : Gᶜ.CliqueFree (s + 1)) (v : α) :
    (Gᶜ.induce (Gᶜ.neighborSet v)).CliqueFree s ∧
      (Gᶜ.induce (Gᶜ.neighborSet v))ᶜ.CliqueFree r := by
  have := cliqueFree_neighborhood (G := Gᶜ) (r := s) (s := r)
    hs (by rwa [compl_compl]) v
  simpa using this

end Structural

section Transfer

variable {α β : Type*} {H : SimpleGraph β}

/-- **Unconditional.** Clique-freeness pulls back along any injective
function: if `H` has no `K_n`, neither does `H.comap f` for injective `f`. -/
theorem cliqueFree_comap_of_injective {f : α → β} (hf : Function.Injective f) {n : ℕ}
    (hH : H.CliqueFree n) : (H.comap f).CliqueFree n := by
  intro t ht
  apply hH (t.map ⟨f, hf⟩)
  refine ⟨?_, by rw [Finset.card_map]; exact ht.card_eq⟩
  intro x hx y hy hxy
  simp only [Finset.coe_map, Set.mem_image, Finset.mem_coe] at hx hy
  obtain ⟨a, ha, rfl⟩ := hx
  obtain ⟨b, hb, rfl⟩ := hy
  exact ht.isClique ha hb (fun h => hxy (congrArg f h))

/-- **Unconditional.** Complementation commutes with `comap` along an
injective function. -/
theorem comap_compl_of_injective {f : α → β} (hf : Function.Injective f) :
    (H.comap f)ᶜ = Hᶜ.comap f := by
  ext a b
  simp only [compl_adj, comap_adj]
  exact ⟨fun ⟨hab, hadj⟩ => ⟨fun h => hab (hf h), hadj⟩,
    fun ⟨hab, hadj⟩ => ⟨fun h => hab (congrArg f h), hadj⟩⟩

/-- **Unconditional.** The engine behind every numeric bound in this file: if
`R(r,s) ≤ m` (as `Ramsey.UpperBound r s m`) and a finite graph `H` has no
`K_r` and no independent `s`-set, then `H` has fewer than `m` vertices. -/
theorem card_lt_of_cliqueFree [Fintype β] {r s m : ℕ} (hub : Ramsey.UpperBound r s m)
    (hr : H.CliqueFree r) (hs : Hᶜ.CliqueFree s) : Fintype.card β < m := by
  by_contra hge
  push_neg at hge
  obtain ⟨f⟩ := Function.Embedding.nonempty_of_card_le (α := Fin m) (β := β) (by simpa using hge)
  have h1 : (H.comap f).CliqueFree r := cliqueFree_comap_of_injective f.injective hr
  have h2 : (H.comap f)ᶜ.CliqueFree s := by
    rw [comap_compl_of_injective f.injective]
    exact cliqueFree_comap_of_injective f.injective hs
  exact (hub (H.comap f)).elim (fun h => h h1) (fun h => h h2)

end Transfer

section DegreeBound

variable {n : ℕ} {G : SimpleGraph (Fin n)} [DecidableRel G.Adj]

/-- **Conditional on `Ramsey.UpperBound 4 5 25`** (an undischarged hypothesis
— see the module docstring). The upper degree bound: if `G` on `Fin n` has no
`K_5` and no independent 5-set, every vertex has degree at most `24`. -/
theorem degree_le_24 (hub45 : Ramsey.UpperBound 4 5 25) (h5 : G.CliqueFree 5)
    (h5c : Gᶜ.CliqueFree 5) (v : Fin n) : G.degree v ≤ 24 := by
  classical
  obtain ⟨hr, hs⟩ := cliqueFree_neighborhood h5 h5c v
  have hcard := card_lt_of_cliqueFree hub45 hr hs
  rw [SimpleGraph.card_neighborSet_eq_degree] at hcard
  omega

/-- **Conditional on `Ramsey.UpperBound 4 5 25`.** The lower degree bound: if
`G` on `Fin n` has no `K_5` and no independent 5-set, every vertex has degree
at least `n - 25`. For `n = 43` this is the usual `18`. -/
theorem degree_ge (hub45 : Ramsey.UpperBound 4 5 25) (h5 : G.CliqueFree 5)
    (h5c : Gᶜ.CliqueFree 5) (v : Fin n) : n ≤ G.degree v + 25 := by
  classical
  obtain ⟨hr, hs⟩ := cliqueFree_nonNeighborhood h5 h5c v
  have hcard := card_lt_of_cliqueFree hub45 hr hs
  rw [SimpleGraph.card_neighborSet_eq_degree] at hcard
  have hdeg := SimpleGraph.degree_compl (G := G) (v := v)
  simp only [Fintype.card_fin] at hdeg
  omega

/-- **Conditional on `Ramsey.UpperBound 4 5 25`.** For `n = 43` specifically:
`18 ≤ d(v)`. -/
theorem degree_ge_18 (hn : n = 43) (hub45 : Ramsey.UpperBound 4 5 25)
    (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5) (v : Fin n) : 18 ≤ G.degree v := by
  have := degree_ge hub45 h5 h5c v
  omega

end DegreeBound

end LeapsInBounds.Proofs.Upper43

#print axioms LeapsInBounds.Proofs.Upper43.degree_le_24
#print axioms LeapsInBounds.Proofs.Upper43.degree_ge_18
