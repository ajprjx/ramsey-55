import LeapsInBounds.Statements.Ramsey
import Mathlib.Data.Fintype.EquivFin

/-!
# R(5,5) ≥ 43 — Geoffrey Exoo's original 42-vertex witness

Exoo's 1989 construction (G. Exoo, "A lower bound for r(5,5)", J. Graph Theory
13(1):97-98, 1989) is a graph on 42 vertices with no 5-clique and no
independent set of size 5, certifying `R(5,5) ≥ 43` (the actual published
bound — not the weaker `R(5,5) ≥ 42` toy certificate on a circulant 41-vertex
graph elsewhere in this project).

Witness data: decoded from `certificates/ramsey/ramsey-5-5-lower-43.g6` in
`daniel-munro/leaps-in-bounds`, whose own metadata says it was "Downloaded
from Geoffrey Exoo's Ramsey constructions page
(https://isu.indstate.edu/ge/RAMSEY/g55.42)" — i.e. this is Exoo's actual
graph, not a reconstruction. Verified independently in Python (networkx)
before this formalization: 42 vertices, 428 edges, degree sequence in
{19,20,21,22}, max clique size 4, max independent set size 4.

Unlike the 41-vertex circulant certificate, this graph is **not**
vertex-transitive (its degrees aren't even constant), so the "shift any
clique to touch vertex 0" trick doesn't apply, and there's no symmetry
reducing the search from all 5-subsets down to quadruples at a fixed vertex.
The two decision procedures below (`no_pentuple_W`, `no_pentuple_Wc`) each
range over up to `42⁵ ≈ 1.3×10⁸` raw 5-tuples and are discharged with
`native_decide`, not kernel `decide` — a deliberate, disclosed choice:
`native_decide` adds an extra trusted-compiler axiom beyond the standard
three, visible in the `#print axioms` output below, rather than attempting a
kernel-only check whose running time on a non-symmetric 42-vertex graph is
unclear.
-/

namespace LeapsInBounds.Proofs.Ramsey55_43

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000

open Finset SimpleGraph

/-- Flattened row-major 42×42 adjacency matrix of Exoo's witness graph. -/
def adjFlat : Array Bool := #[false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, false, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, true, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, false, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, true, true, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, true, true, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, false, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, true, false, false, false, true, true, true, false, true, true, false, true, true, false, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, true, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false, false, false, true, true, false, false, false, false, false, false, false, true, true, true, false, true, true, false, true, true, true, false, true, true, false, true, true, false, true, true, true, false, false, false, false, false, false, false, true, true, true, false, false]

def adjB (i j : Fin 42) : Bool := adjFlat.getD (i.val * 42 + j.val) false

def Wadj (i j : Fin 42) : Prop := adjB i j = true

instance instDecidableRelWadj : DecidableRel Wadj := fun i j =>
  inferInstanceAs (Decidable (adjB i j = true))

theorem dec_W_symm : ∀ i j : Fin 42, Wadj i j → Wadj j i := by native_decide
theorem dec_W_loopless : ∀ i : Fin 42, ¬ Wadj i i := by native_decide

/-- Exoo's witness graph on 42 vertices. -/
def W : SimpleGraph (Fin 42) where
  Adj := Wadj
  symm := ⟨dec_W_symm⟩
  loopless := ⟨dec_W_loopless⟩

/-- A graph with no "bad pentuple" — five pairwise-distinct, pairwise-adjacent
vertices — is clique-free of size 5. Unlike `cliqueFree_of_no_badQuad` in the
41-vertex file, this needs no vertex-transitivity: it quantifies directly
over all 5-subsets via the standard clique-to-tuple extraction. -/
theorem cliqueFree5_of_no_pentuple {n : ℕ} (G : SimpleGraph (Fin n))
    (h : ∀ a b c d e : Fin n,
      a ≠ b → a ≠ c → a ≠ d → a ≠ e → b ≠ c → b ≠ d → b ≠ e → c ≠ d → c ≠ e → d ≠ e →
      ¬ (G.Adj a b ∧ G.Adj a c ∧ G.Adj a d ∧ G.Adj a e ∧
         G.Adj b c ∧ G.Adj b d ∧ G.Adj b e ∧
         G.Adj c d ∧ G.Adj c e ∧ G.Adj d e)) :
    G.CliqueFree 5 := by
  intro t ht
  have h5 : #t = 5 := ht.card_eq
  let e5 : {x // x ∈ t} ≃ Fin 5 := t.equivFinOfCardEq h5
  set g : Fin 5 → Fin n := fun i => (e5.symm i : {x // x ∈ t}) with hg
  have hinj : Function.Injective g := fun i j hh => e5.symm.injective (Subtype.ext hh)
  have hadjg : ∀ i j : Fin 5, i ≠ j → G.Adj (g i) (g j) := fun i j hij =>
    ht.isClique (e5.symm i).property (e5.symm j).property
      (fun hcon => hij (e5.symm.injective (Subtype.ext hcon)))
  exact h (g 0) (g 1) (g 2) (g 3) (g 4)
    (hinj.ne (by decide)) (hinj.ne (by decide)) (hinj.ne (by decide)) (hinj.ne (by decide))
    (hinj.ne (by decide)) (hinj.ne (by decide)) (hinj.ne (by decide))
    (hinj.ne (by decide)) (hinj.ne (by decide)) (hinj.ne (by decide))
    ⟨hadjg 0 1 (by decide), hadjg 0 2 (by decide), hadjg 0 3 (by decide), hadjg 0 4 (by decide),
     hadjg 1 2 (by decide), hadjg 1 3 (by decide), hadjg 1 4 (by decide),
     hadjg 2 3 (by decide), hadjg 2 4 (by decide), hadjg 3 4 (by decide)⟩

/-- The ~1.3×10⁸-case heart of the clique-free side, discharged natively.
Phrased via the raw relation `Wadj`, not the structure projection `W.Adj`, so
instance search has a decidable relation to find directly (mirrors the style
of the 41-vertex file). -/
theorem no_pentuple_W : ∀ a b c d e : Fin 42,
    a ≠ b → a ≠ c → a ≠ d → a ≠ e → b ≠ c → b ≠ d → b ≠ e → c ≠ d → c ≠ e → d ≠ e →
    ¬ (Wadj a b ∧ Wadj a c ∧ Wadj a d ∧ Wadj a e ∧
       Wadj b c ∧ Wadj b d ∧ Wadj b e ∧
       Wadj c d ∧ Wadj c e ∧ Wadj d e) := by native_decide

theorem W_cliqueFree : W.CliqueFree 5 := cliqueFree5_of_no_pentuple W no_pentuple_W

/-- Raw relation for `Wᶜ`, definitionally equal to `Wᶜ.Adj` (which unfolds to
`fun i j => i ≠ j ∧ ¬ W.Adj i j`, and `W.Adj` unfolds to `Wadj`). -/
def Wcadj (i j : Fin 42) : Prop := i ≠ j ∧ ¬ Wadj i j

instance instDecidableRelWcadj : DecidableRel Wcadj := fun i j =>
  inferInstanceAs (Decidable (i ≠ j ∧ ¬ Wadj i j))

/-- The complementary ~1.3×10⁸-case check — no independent 5-set in `W`, i.e.
no 5-clique in `Wᶜ`. -/
theorem no_pentuple_Wc : ∀ a b c d e : Fin 42,
    a ≠ b → a ≠ c → a ≠ d → a ≠ e → b ≠ c → b ≠ d → b ≠ e → c ≠ d → c ≠ e → d ≠ e →
    ¬ (Wcadj a b ∧ Wcadj a c ∧ Wcadj a d ∧ Wcadj a e ∧
       Wcadj b c ∧ Wcadj b d ∧ Wcadj b e ∧
       Wcadj c d ∧ Wcadj c e ∧ Wcadj d e) := by native_decide

theorem Wc_cliqueFree : Wᶜ.CliqueFree 5 := cliqueFree5_of_no_pentuple Wᶜ no_pentuple_Wc

/-- **Main theorem.** `R(5,5) ≥ 43`, from Exoo's actual 1989 witness graph. -/
theorem ramsey_5_5_lower_43 : Ramsey.LowerBound 5 5 43 :=
  ⟨W, W_cliqueFree, Wc_cliqueFree⟩

#print axioms ramsey_5_5_lower_43

end LeapsInBounds.Proofs.Ramsey55_43
