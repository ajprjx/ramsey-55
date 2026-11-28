# Research log 0012 — H1 feasibility and leverage audit

**Starting commit:** `2ffed8f`. This is an audit per explicit task,
not a new research campaign — no code was written, no hypotheses were
tested against the catalogue, and the prior closed avenues (spectral,
cycles 5-10; triangle/K4, cycle 11) were not reopened.

## Phase 1 — Proof landscape

**H1 as currently used** (`Upper43/Basic.lean`, `HYPOTHESES.md`): this
repo only needs the *upper-bound half*, `Ramsey.UpperBound 4 5 25`
(every 25-vertex graph has a `K4` or an independent 5-set) — not the
full equality `R(4,5)=25`. `degree_le_24`, `degree_ge`, `degree_ge_18`
(`Basic.lean`) and `degree_tight_43` (`DegreeBootstrap.lean`, which also
needs the open `C1`) take it as an explicit argument. No other file in
this repo depends on H1 — `CommonNeighborhood.lean`,
`CommonNonNeighborhood.lean`, `H3Discharge.lean`, and `Upper43/
TripleCommonNeighborhood.lean` (cycle 11) all need only base
`(5,5)`-freeness or `H3` (now discharged), checked directly by rereading
each file's hypothesis list.

**FormalConjectures** (re-checked directly, not from memory):
`google-deepmind/formal-conjectures`, `FormalConjectures/Wikipedia/
RamseyNumbers.lean`, current `main` branch:
```lean
@[category research solved, AMS 5]
theorem ramsey_number_four_five : R(4, 5) = 25 := by
  sorry
```
Still a bare `sorry`, tagged "research solved." No other Lean
formalization attempt found.

**The HOL4 proof** (Gauthier & Brown, arXiv:2404.01761, ITP 2024 —
fetched and read directly via `pdftotext`, not a secondhand summary;
supersedes this program's earlier, less precise characterization of it
in `HYPOTHESES.md`). Exact trust story, read from the paper itself:

- The paper's own framing: "we prove this theorem in the interactive
  theorem prover HOL4 **limiting the uncertainty to the small HOL4
  kernel**." This is a real claim, not loose: MiniSat's role is to
  *search for* an unsatisfiability proof, which HOL4's SAT interface
  then replays as a sequence of kernel-checked logical steps ("the
  proof file produced by MiniSat" is reconstructed in HOL4, confirmed
  by the paper's own reproducibility notes on reconstruction cost — "20
  GB per problem... about 3 times longer than the SAT solver call").
  MiniSat's verdict is **not** trusted directly.
- Graph canonicalization (`nauty`) is explicitly **not** kernel-verified
  step-by-step — but its output isn't trusted either: "it is sufficient
  to save the witness permutations used during graph normalization,"
  and those witness permutations *are* checked (a cheap, trusted
  instantiation step) wherever they're used. Same witness-not-search
  pattern this repo already uses for `native_decide`.
- The "custom SAT-solver extended with a graph isomorphism checker"
  (§4.2) proves case-coverage (that the enumeration of `R*(3,5,d)`/
  `R*(4,4,24-d)` "generalizations" is exhaustive) via first-order
  formulas whose branches are directly checked against isomorphism
  witnesses from `nauty` — same pattern, not a separate trust boundary.
- **Net assessment: this is a genuinely fully kernel-checked proof in
  HOL4**, not one resting on an unverified external oracle. This is a
  real correction to this repo's own prior (cycle-1) characterization,
  which described it as "itself trusting an external MiniSat call" —
  true only in the sense that MiniSat is *untrusted as a search engine*
  and its claims are independently re-derived, not that the final
  theorem rests on trusting it.
- **Scale** (from the paper's own §7, Reproducibility): the final
  theory has **828,857 ancestor theories**; the gluing phase alone took
  **9 days across 4 machines** (512GB-1024GB RAM, 40 cores each);
  individual SAT-proof reconstructions needed ~20GB of memory each.
  This is categorically different from `H3`'s minimal port (a complete,
  small, same-logic proof needing only syntax stripping) — there is no
  analogous "just strip the syntax" option here, because HOL4 and Lean
  are different logics with no proof-term translator between them, and
  the proof's *size* (not its logic) is the obstacle regardless.

**Classification (per the four categories asked for):**
1. Proof already available in trusted form: **yes, but in HOL4, not
   Lean** — fully kernel-checked there, not translatable as-is.
2. Proof requiring translation/porting: **not in the H3 sense.** There
   is no HOL4-to-Lean proof-term translator, and even if one existed,
   828,857 theories is not a "port," it's a re-execution.
3. Proof relying on external unverified tooling: **no** — this was
   this repo's prior characterization, and it does not hold up against
   the actual paper text (see above).
4. Proof requiring new mathematical work: **no** — the mathematics
   (McKay-Radziszowski 1995) is settled and the HOL4 formalization
   confirms it with no new mathematical content needed; what's missing
   for Lean is a comparable *engineering* effort, not a mathematical
   one.

## Phase 2 — Formalization feasibility in Lean

**Smallest credible path:** there isn't a small one. Two real options,
both large:
- **(a) Re-run a comparable pipeline against Lean/`native_decide`:**
  reimplement the degree-splitting argument (already structurally
  identical to this repo's own `Basic.lean` — the paper's splitting
  vertex with `d∈{8,10,12}`, neighbors forming an `R(3,5,d)`-graph,
  antineighbors an `R(4,4,24-d)`-graph, is exactly this program's
  `cliqueFree_neighborhood`/`cliqueFree_nonNeighborhood` pattern one
  level up), then independently enumerate all `(3,5,d)`- and
  `(4,4,24-d)`-graphs up to isomorphism (needs a trusted or
  witness-checked canonicalization step — `nauty`-equivalent), then
  either call an external SAT solver per gluing problem and verify its
  output via a trusted Lean-side DRAT/resolution checker (does not
  exist in this repo or, as far as checked, in Mathlib) or encode each
  gluing problem as a decidable proposition and discharge it with
  `native_decide` directly (plausible in principle, since `native_decide`
  already extends this program's trust model the same way it does for
  `Ramsey55_43.lean`, but at a scale — 9 machine-days, 500GB+ RAM,
  hundreds of thousands of cases — far beyond anything run in this
  repo, and with no existing Lean infrastructure for the enumeration/
  generalization/gluing-case-construction steps, which would all need
  to be written from scratch).
- **(b) Translate HOL4's actual proof objects into Lean:** no such
  translator exists between these two systems' kernels; not attempted
  by anyone as far as this audit found, and not something to attempt
  within this program's scope.
- **Required definitions/lemmas already in hand:** the degree-splitting
  structural lemmas (`cliqueFree_neighborhood`, `cliqueFree_
  nonNeighborhood`, `card_lt_of_cliqueFree`) are exactly reusable —
  this part is *not* a gap. The gap is entirely the enumeration +
  gluing computational core.
- **Certificate-based approach:** possible in principle (encode gluing
  problems as `Decidable` propositions, use `native_decide`, matching
  this repo's own established, disclosed precedent) but the *enumeration*
  of all relevant graphs up to isomorphism still needs a trusted or
  witness-checked canonical-form step this repo has no analogue for
  (its own `native_decide` certificate, `Ramsey55_43.lean`, works on
  one fixed graph with no enumeration/isomorphism-class step at all).
- **Independent verification needed:** the full enumeration's
  completeness (that no `(3,5,d)`- or `(4,4,24-d)`-graph is missed) —
  exactly what Gauthier-Brown's custom solver exists to establish, and
  exactly the piece with no Lean counterpart.
- **Expected complexity: very high** — comparable to or exceeding a
  from-scratch repeat of a published ITP-paper-scale formalization
  project (the original took two authors a dedicated effort with
  multi-machine, multi-day computation), not a within-cycle task.

## Phase 3 — Mathematical leverage

The unconditional interval `18 ≤ d(v) ≤ 24` for a hypothetical
43-vertex `(5,5)`-free graph is **already fully derived** in
`Basic.lean` (`degree_ge_18`, `degree_le_24`) — conditionally on H1,
which is mathematically certain (settled since 1995, independently
confirmed via a fully kernel-checked HOL4 proof per Phase 1). Nothing
new needs deriving; discharging H1 in Lean would only remove the
explicit hypothesis argument from these two theorems' types.

**Two concrete deductions, examined honestly:**

1. **`degree_le_24`/`degree_ge_18` become unconditional.** Exact
   mathematical implication: the degree bound holds with no hypothesis
   at all, rather than conditional on an explicit (true, but
   Lean-unverified) argument. **Plausible contradiction path: none
   new.** This is exactly the bound this entire research program
   (cycles 1-11) has already had, used, and built on throughout — it
   was never in doubt mathematically, only in its Lean dependency
   footnote.
2. **`degree_tight_43` drops from two hypotheses (H1 + C1) to one
   (C1 alone).** Exact implication: if `C1` is ever proved or
   discharged, the `[19,22]` tightening becomes available without
   also discharging H1. **Plausible contradiction path: none new**,
   and moot regardless — `C1` itself remains open (cycle 3's finding,
   unchanged), so this is a hypothesis-count reduction on an already-
   conditional result, not a new restriction.

**Neither deduction produces a result not already available,
conditionally, to every cycle of this program since cycle 1.**
Discharging H1 changes the *axiom/trust profile* of existing results,
not their mathematical content, and not what can be derived from them.

## Phase 4 — Decision

- **Proof feasibility: LOW.** Not "medium" — this is not a port (no
  compatible-logic source exists to port, unlike `H3`); it is a
  from-scratch, multi-machine-day, hundreds-of-thousands-of-cases
  computational formalization project, or an unprecedented cross-system
  proof translation. Both are large undertakings in their own right.
- **Main technical obstacle:** scale of the required enumeration +
  gluing-certificate pipeline (not a logical or mathematical gap — the
  mathematics is settled and even the *existing* HOL4 proof is fully
  trustworthy on its own terms).
- **Estimated implementation complexity:** very high — comparable to
  repeating a dedicated ITP-conference-paper formalization effort
  (multi-machine, multi-day compute; new Lean-side infrastructure for
  graph enumeration/canonicalization and SAT-certificate handling that
  does not currently exist in this repo or, as far as checked, in
  Mathlib).
- **Exact unconditional consequences:** `degree_le_24`/`degree_ge_18`
  become hypothesis-free; `degree_tight_43` drops to depending on `C1`
  alone. No new numerical restriction, no new combinatorial fact.
- **Meaningful new leverage toward `R(5,5)≤43`: NO.** Every consequence
  was already available, conditionally, throughout this program; the
  genuine bottleneck this program has repeatedly identified (cycles
  4-11) is a missing *structural* restriction that produces an actual
  numerical contradiction at `n=43` — not an un-formalized-but-certain
  dependency. H1's Lean status has never been what blocked progress.
- **Recommendation: DEFER.** Not abandon — discharging H1 is a
  legitimate, independently valuable formalization target (reducing
  this repo's axiom footprint on a load-bearing, currently-explicit
  dependency), and worth doing *as its own dedicated project* someday.
  But pursuing it now, at this scale, in place of mathematical progress
  on `R(5,5)≤43` itself, would be exactly the substitution this task's
  own instructions warn against: a large engineering effort that
  provides zero new mathematical leverage on the actual open problem.
  This program's genuine next step remains what cycle 11 already
  identified: either attempt the missing triangle-count lower bound
  for `(4,5,d)`-graphs directly, or report that the unconditional
  local-restriction toolkit is saturated and decide on a different
  structural direction — not a detour into H1.
