# Ported from FormalCommons/ramsey

`R33.lean`, `R34Lower.lean`, `R34.lean`, `R35Lower.lean`, `R35.lean` are a
**minimal port**, not an original formalization, of:

- `FormalCommons/ramsey`, `Ramsey/SmallRamsey/R33.lean` (issue closed
  2026-11-18, PR implementing `R(3,3)=6`)
- `Ramsey/SmallRamsey/R34Lower.lean`, `Ramsey/SmallRamsey/R34.lean`
  (`R(3,4)=9`)
- `Ramsey/SmallRamsey/R35Lower.lean` (PR #32, closed 2026-11-18) and
  `Ramsey/SmallRamsey/R35.lean` (PR #54, closed 2026-11-18) — `R(3,5)=14`,
  the milestone this port exists to supply (`research/HYPOTHESES.md` H3).

**Why a port, not a dependency:** FormalCommons/ramsey pins
`leanprover/lean4:v4.36.0-rc2` and a Mathlib revision different from this
repository's (`v4.35.0`). A direct `[[require]]` would need Lake to
reconcile two different Mathlib revisions in one build, which is not a
supported configuration; upgrading this repository's own toolchain to
match was out of scope for discharging a single hypothesis (see
`research/research_log/0005-*.md`).

**What changed from upstream, exactly:** nothing mathematical. Every
theorem statement and every proof step is unmodified. The only edits:

1. Removed the leading `module` line and `public import`/`public section`
   keywords (Lean's module-system syntax, not available/needed on this
   toolchain) and their matching trailing `end`.
2. Rewrote internal imports from `Ramsey.SmallRamsey.*` to
   `LeapsInBounds.External.SmallRamsey.*` to match this repository's
   module path.

No axioms were added or removed by the port. `#print axioms` on the
result (`LeapsInBounds.Proofs.Upper43.H3Discharge`) shows exactly the same
three standard axioms (`propext`, `Classical.choice`, `Quot.sound`) that
upstream reports for these files — no `sorry`, no `native_decide`.

**Do not edit these files to "improve" them.** If FormalCommons/ramsey
revises its proofs, re-port by re-running the same mechanical strip-and-
rewrite, not by hand-patching drift here.

See `LeapsInBounds/Proofs/Upper43/H3Discharge.lean` for the adapter
connecting `Ramsey.not_cliqueFree_three_or_not_indepSetFree_five` (the
ported statement, phrased via `IndepSetFree`) to this repository's own
`Ramsey.UpperBound` shape, and the resulting unconditional
`card_commonNeighborhood_le_13'`.
