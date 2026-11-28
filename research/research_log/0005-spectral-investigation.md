# Research log 0005 — R55-005: discharge H3, spectral investigation

(Numbered 0005, not 0003 as the task brief's filename suggested — logs
0001-0004 already exist on this branch; renumbering preserves them rather
than colliding. See `research/PROOF_STATE.md` history for the full
sequence.)

## 1. Starting repository commit

`42d06b7` — "common-neighborhood triangle-freeness + checked dead end"
(end of cycle 4). Confirmed clean working tree, branch up to date with
origin, before starting. Read `PROOF_STATE.md`, `HYPOTHESES.md`, and all
four prior research logs in full before writing any code, per the
mandatory audit.

## 2. H3 integration status and exact theorem reference

**Discharged.** Committed separately as `350274b` (workstream A, done
first and quickly, as instructed, so it would not consume the cycle).

- Exact upstream theorem: `Ramsey.not_cliqueFree_three_or_not_indepSetFree_five`
  in `FormalCommons/ramsey`, `Ramsey/SmallRamsey/R35.lean` (closed
  2026-11-18), depending on `R34.lean`/`R34Lower.lean`/`R33.lean` in the
  same repo (verified by reading all four files directly, not taking the
  "closed" GitHub issue status on faith).
- Dependency chain inspected: `R35 → R34 (+ R35Lower) → R33 (+ R34Lower)`,
  all standard Mathlib only (`SimpleGraph.{Clique,CycleGraph,Circulant,
  DegreeSum}`, `Data.ZMod.Defs`) — no exotic imports.
- Integration strategy chosen: **minimal port**, not a dependency. Reason:
  `FormalCommons/ramsey` pins `leanprover/lean4:v4.36.0-rc2` and Mathlib
  commit `048fffa1...`; this repo pins `v4.35.0` and Mathlib commit
  `56a00585...`. Lake does not support two different Mathlib revisions in
  one dependency graph. Upgrading this repo's own toolchain to match was
  judged out of scope for discharging one hypothesis (would risk
  disturbing the already-verified `Ramsey55_43.lean` and `Upper43/*`
  files — "preserve existing work").
- Port mechanics (no mathematical changes): stripped `module` /
  `public import` / `public section` syntax (Lean's module system,
  unavailable on the older toolchain) and the matching trailing `end`;
  rewrote internal `Ramsey.SmallRamsey.*` imports to
  `LeapsInBounds.External.SmallRamsey.*`. Built clean on the **first**
  attempt after stripping — no proof-level changes were needed.
- New theorems: `upperBound_three_five : Ramsey.UpperBound 3 5 14` and
  `card_commonNeighborhood_le_13'` (the now-unconditional form of cycle
  4's conditional theorem, kept unchanged alongside it) in
  `Upper43/H3Discharge.lean`.
- `#print axioms` on both: `[propext, Classical.choice, Quot.sound]`
  only. No `sorry`, no `native_decide`, no axioms added — matches
  upstream's own reported guarantees exactly.
- Full provenance documented in
  `LeapsInBounds/External/SmallRamsey/README.md`.

## 3. Mathematical model and assumptions (Workstream B)

`G` on `Fin 43`, `A` its adjacency matrix (symmetric, zero diagonal, 0/1
entries), `Ā = J - I - A`. Unconditional facts used: `18 ≤ d(v) ≤ 24`
(`Basic.lean`, conditional only on H1, already in the baseline). `C1`
(`[19,22]`) used only where explicitly labeled conditional, per
instruction — and it turns out not to help either time it was tried (see
§8).

## 4. Derived spectral identities

- `tr(A²) = 2|E(G)|` (standard).
- `tr(A³) = 6T(G)` (standard; not used further this cycle beyond citing
  it — see §8 for why the triangle route is closed).
- **`tr(A⁴) = Σ_v d(v)² + Σ_{i≠j} codeg(i,j)²`**, derived from scratch
  (not looked up): `(A⁴)_{ii} = Σ_j (A²)_{ij}²` since `A²` is symmetric,
  and `(A²)_{ii} = d(i)`, `(A²)_{ij} = \mathrm{codeg}(i,j)` for `i≠j`.
  Verified exactly on 5 real graphs (`spectral_explore.py`) before relying
  on it further.
- **New dual lemma, derived this cycle:** for *non*-adjacent `a,b`, the
  common *non*-neighborhood is independent-triple-free, by applying the
  existing edge lemma (`cliqueFree_commonNeighborhood`, cycle 4) to `Ḡ`
  instead of `G` (non-adjacency in `G` is adjacency in `Ḡ`). Unconditional
  on H3 (now discharged): size `≤ 13`, the exact dual of the edge bound.
  Formalized and Lean-checked: `Upper43/CommonNonNeighborhood.lean`,
  `card_commonNonNeighborhood_le_13` — `[propext, Classical.choice,
  Quot.sound]` only.
- From this, an exact (not approximate) codegree bound for non-adjacent
  pairs via inclusion-exclusion: `|nonN(a)∩nonN(b)| = (n-2) - d(a) - d(b)
  + codeg(a,b) ≤ 13` gives `codeg(a,b) ≤ d(a) + d(b) - (n-15)` for
  non-adjacent `a,b` (n=43: `≤ d(a)+d(b)-28`). This is always at least as
  tight as the trivial `codeg ≤ 24` bound, since `d(a)+d(b) ≤ 48 < 28+24`
  always — a genuine, if modest, tightening, confirmed on real n=42 data
  with zero violations (142,290 pairs checked, max exactly 13).

## 5. Exact computational results

`spectral_bound_check.py`, exact rational arithmetic (`fractions.Fraction`)
throughout, not floating point, for the theoretical bound; `spectral_explore.py`
for the real-data identity/lemma checks.

**The coupled candidate attempted:** combine the 4th-moment identity with
the two codegree bounds (edge `≤13`, non-edge `≤ d(i)+d(j)-28`) for an
*upper* bound on `tr(A⁴)`, and Cauchy–Schwarz on the eigenvalues of `A²`
(`tr(A⁴) ≥ (tr(A²))²/n`) for a *lower* bound. This is a genuinely
different coupling from cycle 4's triangle-counting attempt: it uses the
4th moment and codegree-*squared* sums, not edge counts and the
triangle-counting identity, and it brings in an actual spectral inequality
(Cauchy-Schwarz on eigenvalues) rather than pure combinatorial counting.

**Result: no contradiction, and not a close call.** Computed exactly
across the full valid range of `e(G)` for `n=43` (both the generic
`[18,24]` degree bound and, separately and clearly labeled, the
`C1`-conditional `[19,22]`): the upper bound exceeds the lower bound by
**at least ~246,000** at every point in the generic range, and **at least
~317,000** under C1 (C1 makes it worse, as it did in cycle 4 — tightening
the degree range tightens the spread the inequality needs, but the
quadratic terms dominate unfavorably). This margin is not "a bit of
slack" — it is 15-20× the lower bound itself at the relevant scale.

**Real-data calibration** (sample of 30 of the 328 known n=42 graphs):
actual `tr(A⁴) - (tr(A²))²/n` ranges 157,677-168,890, the *same order of
magnitude* as the theoretical worst-case gap above. This is the
informative part: it shows the gap isn't an artifact of loose bounding —
*real* Ramsey-extremal graphs sit this far above the Cauchy-Schwarz floor
too. The floor itself is just a weak lower bound for graphs at this
density (~50%) and size; it is tight only for graphs with very special,
near-strongly-regular eigenvalue structure, which these graphs are far
from. That is a structural reason, not a bounding artifact, and it means
no amount of tightening the codegree inputs alone would plausibly close
this particular gap — the weak link is the Cauchy-Schwarz lower bound
itself, not the Ramsey-specific upper-bound ingredients.

## 6. Catalogue validation results

- `tr(A⁴)` identity: exact match on 5 sampled real graphs.
- New non-edge codegree lemma: **zero violations** across all 142,290
  non-adjacent pairs in the full 328-graph catalogue; max observed exactly
  13 (tight, mirroring the edge case's exact max of 13 from cycle 4).
- Real `tr(A⁴)` vs. Cauchy-Schwarz floor: computed on 30 real graphs (not
  all 328 — the full computation is cheap per graph but 30 already
  showed a stable, narrow range, so the remainder was not run; flagged as
  a sample, not exhaustive, unlike the codegree checks above).

## 7. Candidate lemmas and their proofs or counterexamples

| Lemma | Status | Proof/disproof |
|---|---|---|
| `card_commonNeighborhood_le_13'` (edge codegree ≤13) | **Proved, unconditional** | H3 discharge + cycle 4's structural lemma |
| `card_commonNonNeighborhood_le_13` (non-edge, dual) | **Proved, unconditional** | This cycle; Lean-checked |
| Coupled `tr(A⁴)` + Cauchy-Schwarz contradiction | **Ruled out** | Exact computation, both generic and C1-conditional degree ranges; margin ~15-20× |

## 8. Failed approaches and why they failed

Only one new approach was attempted this cycle (the coupled spectral
bound above); it failed because the Cauchy-Schwarz lower bound on `tr(A⁴)`
is structurally too weak for graphs at this size and density, confirmed
against real data, not just by loose theoretical bounding. Per the
brief's explicit instruction, the triangle-counting approach (cycle 4) was
**not** repeated.

One avenue was considered and explicitly **not** attempted, for
transparency: a Hoffman/ratio-bound-style argument using the smallest
eigenvalue `λ_min` of `A`, in the direction "`α(G)≤4` forces `λ_min` to be
very negative, which may conflict with other eigenvalue constraints."
This is a genuinely different spectral tool (not yet tried in this
program) but developing the exact inequality correctly — especially its
generalization to a non-regular graph — needs more care than remained in
this cycle's budget after the coupled-moment investigation. Flagged as
the most promising untried idea, not abandoned as unpromising.

## 9. Does any result change the feasible structure of a hypothetical 43-vertex graph?

**Yes, modestly, and only at the local level, not via the spectral
coupling.** The new non-edge codegree bound (`≤13`, unconditional) is a
real, previously-undocumented-in-this-program restriction, parallel to
the edge bound from cycle 4. Like that one, it is a known-flavor local
fact (the dual of Angeltveit-McKay's `K∈R(3,5,d)`), not something that by
itself narrows the n=43 search space in a way this cycle could show. The
spectral coupling attempted on top of both bounds together produced no
restriction at all — ruled out cleanly, with a real margin, not left
ambiguous.

## 10. Recommended next research step

Two live candidates, not decided unilaterally:

1. **Develop the Hoffman/ratio-bound idea properly** (§8) — the one
   spectral tool in the brief's B3 list not yet tried, and the gap
   analysis above suggests the *lower*-bound side (not the upper-bound
   codegree side) is where this program's spectral attempts keep losing;
   a bound that constrains `λ_min` *from the Ramsey side* rather than
   bounding moments *from the degree side* might behave differently.
2. **Treat the local-restriction program (codegree bounds, degree
   bounds) as likely saturated** with tools available at this scale, and
   decide whether the research program's next cycle should be literature
   reading (is there a known spectral Ramsey technique for exactly this
   regime?) rather than more from-scratch derivation.

No recommendation is made between these; both are reasoned, not
arbitrary, and the choice affects how the next cycle should be briefed.
