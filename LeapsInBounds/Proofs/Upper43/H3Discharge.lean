import LeapsInBounds.Proofs.Upper43.CommonNeighborhood
import LeapsInBounds.External.SmallRamsey.R35

/-!
# Discharging H3: `R(3,5) ≤ 14` is no longer an open hypothesis here

`research/HYPOTHESES.md` H3. The theorem `Ramsey.not_cliqueFree_three_or_not_indepSetFree_five`
in `LeapsInBounds.External.SmallRamsey.R35` is a **minimal port** of
`FormalCommons/ramsey`'s `Ramsey/SmallRamsey/{R33,R34,R34Lower,R35,R35Lower}.lean`
(closed as complete 2026-11-18; upstream commit tracked in that port's own
files — see `LeapsInBounds/External/SmallRamsey/README.md`). The port was
necessary, not optional: that repository pins `leanprover/lean4:v4.36.0-rc2`
and a different Mathlib revision than this one (`v4.35.0`), so a direct
`[[require]]` dependency was not attempted (two different Mathlib revisions
in one Lake build is not a supported configuration, and upgrading this
repository's own toolchain to match was out of scope for discharging one
hypothesis — see `research/research_log/0005-*.md`). The port changes
**no mathematics and no proof steps**: every file is copied verbatim except
for stripping the module-system syntax (`module`, `public import`,
`public section`) that this repository's older toolchain doesn't parse, and
rewriting the internal `Ramsey.SmallRamsey.*` import paths to this
repository's namespace. `#print axioms` on the result (checked below) shows
the same three standard axioms as upstream reports — no weakening.

This file does the one-line adaptation from the port's `IndepSetFree`-based
statement to this repository's own `Ramsey.UpperBound` shape
(`Statements/Ramsey.lean`), then discharges `card_commonNeighborhood_le_13`
unconditionally.
-/

namespace LeapsInBounds.Proofs.Upper43

open SimpleGraph

/-- `R(3,5) ≤ 14`, in this repository's own `Ramsey.UpperBound` shape, proved
(not assumed) by specializing the ported `R35.lean` theorem to `Fin 14`. -/
theorem upperBound_three_five : Ramsey.UpperBound 3 5 14 := by
  intro G
  rcases Ramsey.not_cliqueFree_three_or_not_indepSetFree_five G (by simp) with h | h
  · exact Or.inl h
  · refine Or.inr fun hc => h ?_
    rwa [SimpleGraph.cliqueFree_compl] at hc

/-- **Unconditional.** `H3` is discharged: for every edge `{a,b}` of a
`(5,5)`-free graph, `|N(a) ∩ N(b)| ≤ 13` — no hypothesis left to supply.
Compare `card_commonNeighborhood_le_13` in `CommonNeighborhood.lean`, kept
unchanged as the conditional form for anyone not importing this file. -/
theorem card_commonNeighborhood_le_13' {α : Type*} [Fintype α] [DecidableEq α]
    {G : SimpleGraph α} [DecidableRel G.Adj]
    (h5 : G.CliqueFree 5) (h5c : Gᶜ.CliqueFree 5) {a b : α} (hab : G.Adj a b) :
    Fintype.card ↥(G.neighborSet a ∩ G.neighborSet b) ≤ 13 :=
  card_commonNeighborhood_le_13 upperBound_three_five h5 h5c hab

#print axioms upperBound_three_five
#print axioms card_commonNeighborhood_le_13'

end LeapsInBounds.Proofs.Upper43
