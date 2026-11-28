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

## H2 — none yet

No other hypotheses have been introduced. (Reserved section; update if the
pointed-graph/gluing work introduces more, e.g. specific small Ramsey values
`R(4,4)=18`, `R(3,5)=14`, etc., which the Angeltveit–McKay method also
leans on at various points and which should each get the same treatment —
checked against existing formalizations before being assumed.)
