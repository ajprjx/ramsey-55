import LeapsInBounds.Proofs.Upper43.Basic

/-!
# Conditional degree-bootstrap from n=42 to n=43

Part of the research program toward `R(5,5) ≤ 43` (see
`research/PROOF_STATE.md`, `research/HYPOTHESES.md`,
`research/conjectures/C1-degree-19-22.md`). This file does **not** resolve
`R(5,5) ≤ 43`; it formalizes one conditional implication discovered while
looking for a restriction that is not an implementation of the
Angeltveit–McKay gluing method.

**The real, verified fact behind this file:** every one of the 656 known
`(5,5,42)`-graphs (McKay, Radziszowski, Exoo, 1989–1997) has every vertex
degree in `{19,...,22}` — strictly tighter than the generic, provable
`[17,24]` bound for `n=42`. McKay & Radziszowski state this as an
*empirical* fact about their found catalogue, explicitly **not** a theorem
("For completeness, we give some information on the known (5,5,42)-graphs
... All the vertices have degrees between 19 and 22, inclusive" — no proof
given, and the catalogue's completeness is explicitly conjectured, not
proven). This repository confirmed the `[19,22]` range by decoding and
directly checking all 328 catalogued graphs (and their 328 complements)
from `users.cecs.anu.edu.au/~bdm/data/r55_42some.g6` — see
`research/conjectures/C1-degree-19-22.md` for the data and a documented,
failed attempt to prove it via the excess-identity + `E(4,5,n)` linear
relaxation (the natural, non-gluing proof route).

**What this file proves, conditionally:** *if* that empirical fact is
actually a theorem — every `(5,5)`-free graph on any 42-element type has
degree in `[19,22]`, call this hypothesis `C1` — *then* every hypothetical
`(5,5,43)`-graph also has every vertex degree in `[19,22]`, not merely the
generic `[18,24]`. This is **not** the Angeltveit–McKay gluing method: no
pointed graphs, no edge-filling search, no SAT. It is a one-step
vertex-deletion bootstrap, reusing `degree_le_24` from `Basic.lean` (itself
conditional on `R(4,5) ≤ 25`, `HYPOTHESES.md` H1) only to guarantee a
non-neighbour of the target vertex exists to delete.

Both `C1` and `R(4,5)≤25` are explicit, undischarged function arguments —
visible in the type of `degree_tight_43`, not hidden axioms.
-/

namespace LeapsInBounds.Proofs.Upper43

set_option maxHeartbeats 1000000

open Finset SimpleGraph

/-- **Conditional on `Ramsey.UpperBound 4 5 25` and on `C1`** (every
`(5,5)`-free graph on a 42-element type has every degree in `[19,22]` — an
empirically-supported but *unproven* hypothesis; see the module docstring
and `research/conjectures/C1-degree-19-22.md`). If both hold, every
hypothetical `(5,5,43)`-graph has every vertex degree in `[19,22]` too —
tighter than the generic `[18,24]`. -/
theorem degree_tight_43 (hub45 : Ramsey.UpperBound 4 5 25)
    (C1 : ∀ (β : Type) [Fintype β] [DecidableEq β], Fintype.card β = 42 →
      ∀ (G' : SimpleGraph β) [DecidableRel G'.Adj],
        G'.CliqueFree 5 → G'ᶜ.CliqueFree 5 → ∀ v', 19 ≤ G'.degree v' ∧ G'.degree v' ≤ 22)
    {G : SimpleGraph (Fin 43)} [DecidableRel G.Adj]
    (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5) (v : Fin 43) :
    19 ≤ G.degree v ∧ G.degree v ≤ 22 := by
  classical
  -- `v` has at most 24 neighbours (Basic.lean), hence fewer than 42, hence a non-neighbour.
  have hle24 : G.degree v ≤ 24 := degree_le_24 hub45 h5 h5c v
  obtain ⟨w, hwv, hwadj⟩ : ∃ w, w ≠ v ∧ ¬ G.Adj v w := by
    by_contra hcon
    push_neg at hcon
    have hsub : ({v} : Finset (Fin 43))ᶜ ⊆ G.neighborFinset v := by
      intro w hw
      simp only [Finset.mem_compl, Finset.mem_singleton] at hw
      exact (mem_neighborFinset G v w).2 (hcon w hw)
    have hcard2 : 42 ≤ G.degree v := by
      have h1 : #({v} : Finset (Fin 43))ᶜ = 42 := by
        rw [Finset.card_compl, Finset.card_singleton, Fintype.card_fin]
      have h2 : #({v} : Finset (Fin 43))ᶜ ≤ #(G.neighborFinset v) :=
        Finset.card_le_card hsub
      have h3 : #(G.neighborFinset v) = G.degree v := rfl
      omega
    omega
  -- Delete `w`: `G.induce s` for `s = {w}ᶜ` is a `(5,5,42)`-graph.
  classical
  let s : Set (Fin 43) := ({w} : Set (Fin 43))ᶜ
  have hscard : Fintype.card s = 42 := by
    show Fintype.card (({w} : Set (Fin 43))ᶜ : Set (Fin 43)) = 42
    rw [Fintype.card_compl_set]
    simp
  have hvs : v ∈ s := by show v ∈ ({w} : Set (Fin 43))ᶜ; simp [Ne.symm hwv]
  have hG'5 : (G.induce s).CliqueFree 5 :=
    (cliqueFree_induce_iff (G := G) s 5).2 h5.cliqueFreeOn
  have hG'5c : (G.induce s)ᶜ.CliqueFree 5 := by
    have hcommute : (G.induce s)ᶜ = Gᶜ.induce s := by
      ext a b
      simp only [compl_adj, induce_adj, Ne, Subtype.ext_iff]
    rw [hcommute]
    exact (cliqueFree_induce_iff (G := Gᶜ) s 5).2 h5c.cliqueFreeOn
  have hdeg := C1 s hscard (G.induce s) hG'5 hG'5c ⟨v, hvs⟩
  have hdeq : (G.induce s).degree (⟨v, hvs⟩ : s) = G.degree v := by
    apply degree_induce_of_neighborSet_subset
    intro x hx
    simp only [mem_neighborSet] at hx
    have hxv : x ≠ w := fun h => hwadj (h ▸ hx)
    show (x : Fin 43) ∈ ({w} : Set (Fin 43))ᶜ
    simp [hxv]
  rwa [hdeq] at hdeg

end LeapsInBounds.Proofs.Upper43

#print axioms LeapsInBounds.Proofs.Upper43.degree_tight_43
