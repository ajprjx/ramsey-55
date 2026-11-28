# Hypotheses, dependencies, and their formal status

Every entry here is either (a) an explicit, named Lean hypothesis that some
theorem in this repo takes as an argument (never a silent global axiom), or
(b) a mathematical fact the research program depends on informally. Status
is tracked honestly, including "not formalized."

## H1 — `Ramsey.UpperBound 4 5 25` (i.e. `R(4,5) ≤ 25`)

**Used by:** `degree_le_24`, `degree_ge`, `degree_ge_18` in
`LeapsInBounds/Proofs/Upper43/Basic.lean`, as an explicit function argument.

**Mathematical status:** proved on paper. McKay, B.D. and Radziszowski, S.P.,
"R(4,5) = 25", J. Graph Theory, 1995 (via computer search). This is the hard
direction (upper bound); the lower bound `R(4,5) ≥ 25` (a 24-vertex witness
graph) was known earlier and is much easier.

**Formal status: does not exist in Lean, as of 2026-11-28.**

- `google-deepmind/formal-conjectures`,
  `FormalConjectures/Wikipedia/RamseyNumbers.lean` (added in PR #6004):
  ```lean
  @[category research solved, AMS 5]
  theorem ramsey_number_four_five : R(4, 5) = 25 := by
    sorry
  ```
  A bare `sorry`. Cites the result, proves nothing.
- The only genuine machine check anywhere: Gauthier, T. and Brown, C.E.,
  "A Formal Proof of R(4,5)=25", arXiv:2404.01761 (2024) — in **HOL4**, not
  Lean, and that proof itself trusts an external MiniSat call via HOL4's SAT
  interface (plus a custom SAT-solver-with-isomorphism-checker for coverage),
  not a purely kernel-checked argument even in its own system.
- No porting attempt from HOL4 to Lean is known to this repository's authors.

**Why this matters for the whole program, not just the degree bound:** every
published `R(5,5)` upper-bound argument (McKay–Radziszowski 1995,
Angeltveit–McKay 2017 and 2024) starts from exactly this degree restriction.
If the goal is a *Lean-checked* proof of `R(5,5) ≤ 43` with no undischarged
numeric dependencies, `R(4,5) ≤ 25` has to be proved in Lean at some point —
either by porting/redoing Gauthier–Brown's gluing-lemma argument, or by a
different route entirely. This is not a side quest; it is probably the
single largest piece of missing infrastructure for this entire research
direction, and formalizing it would itself be a publishable result
independent of whether `R(5,5) ≤ 43` is ever reached.

**Decision:** keep it as an explicit hypothesis for now, not attempt to
discharge it, and make sure every theorem that needs it says so in its type.
Revisit if/when the research program needs sharper structural facts than the
bare degree bound — at that point, discharging H1 in Lean may become the
higher-value task in its own right (see `PROOF_STATE.md`'s task-selection
criteria).

## H2 — C1: every `(5,5,42)`-graph has degree in `[19,22]`

**Used by:** `degree_tight_43` in
`LeapsInBounds/Proofs/Upper43/DegreeBootstrap.lean`, as an explicit function
argument. Full detail, data, and a documented failed proof attempt:
`research/conjectures/C1-degree-19-22.md`.

**Mathematical status: open.** True for all 656 known examples (confirmed
directly against the real catalogue, not a secondary summary — see the
conjecture file). McKay & Radziszowski (1997) report it as an empirical
observation about their catalogue, explicitly not as a theorem, and their
catalogue's completeness is itself only conjectured. Tried the natural
proof route (excess-identity + `E(4,5,n)`/`e(4,5,n)` linear relaxation) and
found it too loose to decide the question either way.

**Formal status:** stated as an explicit hypothesis only; not attempted as
a target for proof or refutation beyond the relaxation above. Not known to
be true or false in general (only empirically true for the known 656).

**Why it's tracked separately from H1:** H1 (`R(4,5)≤25`) is a settled
mathematical fact with no Lean proof yet. H2 (C1) is not even settled
mathematically — it's an open conjecture this research program raised
itself. Do not conflate "no Lean proof" (H1's situation) with "no proof at
all, possibly false" (H2's situation) when deciding what to work on next.

## H3 — `Ramsey.UpperBound 3 5 14` (i.e. `R(3,5) ≤ 14`)

**Used by:** `card_commonNeighborhood_le_13` in
`LeapsInBounds/Proofs/Upper43/CommonNeighborhood.lean`, as an explicit
function argument. See `research/conjectures/
common-neighborhood-triangle-count.md`.

**Mathematical status:** classical, settled, much older and easier than
`R(4,5)=25` (Kalbfleisch-era, 1960s).

**Formal status: unlike H1, this one DOES have a complete Lean proof,
elsewhere, as of 2026-11-18.** FormalCommons/ramsey,
`Ramsey/SmallRamsey/R35.lean` (upper half, issue #12/PR #54) and
`Ramsey/SmallRamsey/R35Lower.lean` (lower half, issue #8/PR #32, an
explicit circulant graph on `ZMod 13` with connection set the nonzero
cubes `{1,5,8,12}`). Both closed as complete, no `sorry`, standard three
axioms only, no `native_decide`.

**Decision:** kept as an explicit hypothesis here rather than importing
FormalCommons/ramsey as a dependency this cycle (would need pinning their
repo/commit in `lakefile.toml` and checking their exact statement matches
`Ramsey.UpperBound 3 5 14`'s shape here — a real but bounded integration
task, unlike H1 which has no proof to import at all). **This is the right
next candidate if the research program wants to discharge a hypothesis
rather than add another conditional result** — concretely bounded, with a
known-good source, unlike H1.
