# Proof state: `R(5,5) ≤ 43`

**Status: not established, and not close.** This file exists to prevent
activity from being mistaken for progress. Read `HYPOTHESES.md` before
building on anything here.

## What is actually proved (branch `research/upper-43`)

1. **`LeapsInBounds/Proofs/Upper43/Basic.lean`**, unconditionally
   (`propext, Classical.choice, Quot.sound` only, no `sorry`, no
   `native_decide`):
   - `cliqueFree_neighborhood`: for any graph `G` with no `K_(r+1)` and no
     independent `s`-set, the induced subgraph on `N(v)` has no `K_r` and no
     independent `s`-set, for every vertex `v`.
   - `cliqueFree_nonNeighborhood`: the symmetric statement for the
     non-neighborhood.
   - `card_lt_of_cliqueFree`: if `R(r,s) ≤ m` and a finite graph has no `K_r`
     and no independent `s`-set, it has fewer than `m` vertices.
2. **Conditionally**, on an explicit, undischarged hypothesis
   `Ramsey.UpperBound 4 5 25` passed as a function argument (not a hidden
   axiom — see every call site):
   - `degree_le_24`, `degree_ge`, `degree_ge_18`: the standard
     `18 ≤ d(v) ≤ 24` degree bound for a hypothetical (5,5,43)-graph.
3. **Conditionally, on two hypotheses** (`Ramsey.UpperBound 4 5 25` again,
   plus a new one, `C1`): `degree_tight_43` in `Upper43/DegreeBootstrap.lean`
   — if every `(5,5,42)`-graph has degree in `[19,22]` (`C1` — true for all
   656 known examples, but an open conjecture, not a literature theorem;
   see `research/conjectures/C1-degree-19-22.md`), then every hypothetical
   `(5,5,43)`-graph does too, tightening `[18,24]` to `[19,22]`. This is
   **not** gluing/SAT/LP — a one-step vertex-deletion argument. `C1` itself
   is neither proved nor refuted; a natural proof attempt (excess-identity
   LP relaxation) was tried and found insufficient — see the conjecture
   file for the real numbers.
4. **Unconditionally**: `cliqueFree_commonNeighborhood` in
   `Upper43/CommonNeighborhood.lean` — for an edge `{a,b}` of a `(5,5)`-free
   graph, `N(a)∩N(b)` is triangle-free. **Not a new fact** — it's the same
   `K∈R(3,5,d)` building block Angeltveit-McKay's gluing method already
   uses; proved independently here via existing machinery, disclosed as
   such. The original conditional corollary `card_commonNeighborhood_le_13`
   (on `Ramsey.UpperBound 3 5 14`, `H3`) is kept unchanged in the same file;
   its hypothesis is now discharged (see item 5 and `HYPOTHESES.md`).
   A genuinely different (pure counting, non-gluing) attempt to leverage
   the bound into a global contradiction for n=43 was tried and found, by
   exact computation across the full degree range, to fail with a large
   margin — see `research/conjectures/common-neighborhood-triangle-count.md`.
5. **Unconditionally (H3 discharged this cycle — `H3Discharge.lean`):**
   `card_commonNeighborhood_le_13'` (edge codegree ≤13, no hypothesis left)
   and the new dual `card_commonNonNeighborhood_le_13` (non-edge codegree
   ≤13, same bound). A coupled spectral attempt — the exact `tr(A^4)`
   identity plus these codegree bounds, checked against a Cauchy-Schwarz
   lower bound on spectral moments — was tried and ruled out by exact
   computation, margin ~15-20x, confirmed against real data as a
   structural (not just loose-bounding) gap. See
   `research/research_log/0005-spectral-investigation.md`.

This is exactly the standard first step every published `R(5,5)` upper-bound
paper (McKay–Radziszowski, Angeltveit–McKay) takes. It is bookkeeping, not a
new mathematical result — its only value here is that it's machine-checked,
and that it makes the `R(4,5) ≤ 25` dependency explicit instead of silently
assumed.

6. **Unconditionally:** `cliqueFree_tripleCommonNeighborhood` and
   `card_tripleCommonNeighborhood_le_4` in
   `Upper43/TripleCommonNeighborhood.lean` — for a triangle `{v,x,y}` of a
   `(5,5)`-free graph, `N(v)∩N(x)∩N(y)` is an independent set of size
   `≤4` (the natural `k=3` extension of items 4-5's `k=1,2` pattern).
   Yields `K4(G)≤Triangles(G)` globally. **Not** combinable with any
   existing or literature-available bound into a contradiction — the
   needed triangle-count lower bound for `(4,5,d)`-graphs at `d=18..22`
   does not exist in the literature (McKay-Radziszowski 1997 compute it
   only for `d=23,24`, for a different theorem) and isn't derivable from
   generic principles at this density (Goodman's bound is vacuous here).
   See `research/campaigns/triangle-k4-distributions/`.
7. **Mathematically proved (by hand, not yet formalized in Lean — not
   warranted, see below):** for a hypothetical `(5,5,n)`-free graph's
   neighborhood `N(v)`, `(1/2)·paws(N(v)) + (4/3)·diamonds(N(v)) ≤
   (d(v)/2)·triangles(N(v))`, unconditional. Derived from `K4`-freeness
   of `N(v)` (item 1) plus the triple-common-neighborhood bound (item
   6), via a per-triangle combinatorial split. Combined with the
   conditional `[18,24]` degree bound, falls short of a contradiction
   by a small, precisely quantified margin (`0.75` per triangle at the
   best case, `d=24`) — not closed; see
   `research/campaigns/theorem22-m4-specialization/`. Also corrects an
   error from the same investigation's first pass: non-neighborhoods
   are **not** `K4`-free (only independent-4-set-free) — a claim
   repeated across cycles 13 and the task that introduced this cycle,
   caught and fixed here.

   **Closed, cycle 2 (`research_log/0015`):** checked whether this
   per-triangle bound admits a sharper version (the one narrowly-scoped
   follow-up question left open above). It does not — and provably so,
   not just "none found": real `(5,5,42)`-free graphs contain triangles
   that meet the bound with **exact equality** (witness: catalogue
   graph `0`, vertex `39`, `d=22`, triangle `{9,30,40}`,
   `a_T=0,b_T=10,c_T=9`), at every observed degree including `d=22`, one
   of the exact target degrees. No uniform per-triangle improvement can
   exist. This direction is closed; no cycle 3 was run (the agent-loop
   policy's "stop early when the direction is a no-go" applies, and
   running a third cycle on the same inequality would violate its "do
   not repeat failed inequalities" rule).

## What is NOT established

- `R(5,5) ≤ 43` itself: no progress. Nothing below the degree-bound level has
  been attempted (pointed-graph gluing, SAT enumeration, LP certificates,
  anything from the Angeltveit–McKay machinery).
- `Ramsey.UpperBound 4 5 25` (i.e. `R(4,5) ≤ 25`) in Lean: does not exist
  anywhere, by anyone, as of this writing. See `HYPOTHESES.md` — this is the
  load-bearing open dependency for this entire research direction, not a
  minor gap.
- Any LP relaxation, exact rational certificate, or structural restriction
  beyond the degree bound.
- Any enumeration, SAT encoding, or covering-theorem argument.

## Repository structure (deliberately smaller than the suggested template)

The original task brief suggested a five-file split
(`Basic/LocalBounds/PointedGraphs/Enumeration/Certificates/Main.lean`) and an
`engine/` directory with `graph/lp/sat/enumeration` subdirectories. Only the
first of those pieces exists. Creating four empty placeholder files and four
empty engine subdirectories would misrepresent how much scaffolding has
actually been built; they'll be added when (if) there's real content for
them. Right now: one Lean file, one research log, this file, and the
dependency/hypothesis tracking below.

## Why this is hard (not a rhetorical caveat — a sourced finding)

Angeltveit & McKay's own paper (arXiv:2409.15709, Section 8, verbatim):
*"We believe that future improvements to the upper bound on R(5,5) will
need new theoretical insights, as an excessive amount of computer time
would be required to apply the same method."* Getting from 48 to 46 cost
the two authors a combined ~80 CPU-years (independent SAT-solver-based
implementations). This is not a reason to never try; it is a reason not to
build LP/SAT/enumeration infrastructure that mimics their method expecting
it to reach 43 — the people who wrote that method say it won't, and they
are the ones who would know. See `research_log/0002-reading-angeltveit-
mckay.md`.

## History

- 2026-11-28: R55-001 executed. Structural neighborhood lemma proved
  unconditionally; degree bound proved conditional on `R(4,5) ≤ 25`;
  identified that this dependency has no Lean formalization anywhere. See
  `research_log/0001-r55-001.md`.
- 2026-11-28: read Angeltveit–McKay's actual R(5,5)≤46 paper in full
  (direct PDF extraction, not a secondhand summary, after catching a bad
  first-pass summary with invented terminology). Finding above. See
  `research_log/0002-reading-angeltveit-mckay.md`.
- 2026-11-28: found and tested a non-gluing candidate (C1, the n=42 degree
  range `[19,22]`) against the real 656-graph catalogue; proved the
  conditional bootstrap to n=43 in Lean; found the natural proof attempt
  for C1 itself insufficient. See `research_log/0003-C1-degree-conjecture.md`
  and `research/conjectures/C1-degree-19-22.md`.
- 2026-11-28: edge common-neighborhoods proved triangle-free (not novel,
  disclosed as Angeltveit-McKay's own building block); a different,
  non-gluing counting combination with it tried and ruled out exactly.
  See `research_log/0004-common-neighborhood-triangles.md`.
- 2026-11-28 (R55-005): discharged H3 (`R(3,5)≤14`) via a minimal port of
  FormalCommons/ramsey, not a dependency (toolchain/Mathlib-revision
  mismatch). Derived and proved the dual non-edge codegree bound. Tried a
  coupled spectral argument (exact `tr(A^4)` identity + both codegree
  bounds vs. a Cauchy-Schwarz moment inequality); ruled out exactly, with
  a large, real-data-confirmed margin. See
  `research_log/0005-spectral-investigation.md`.
- 2026-11-28 (R55-006): checked, symbolically by hand (no code needed),
  whether Hoffman-type ratio bounds (incl. the Godsil-Newman non-regular
  generalization) or the spectral Turán theorem (Guiduli/Nikiforov) force
  `ω(G)≥5` or `α(G)≥5`. Neither does: Hoffman-type bounds are
  categorically the wrong direction (they upper-bound `α`, never force it
  large); spectral Turán fails by a clean, quantifiable margin (needs
  `e(G)>693`, but the degree bound caps `e(G)≤516`). No escalation to
  interlacing/theta/SDP, per the brief's conditional-escalation rule — the
  initial approach produced no restriction to build on. See
  `research_log/0006-direct-spectral-attack.md`.
- 2026-11-28 (R55-007): checked whether degree+codegree data can
  strengthen the `λ_max` lower bound enough to close cycle 6's gap
  (needed `+3.82`, i.e. 16% relative). Degree-vector Rayleigh quotient:
  real but ~100x-too-small improvement (`+0.03` to `+0.04`, validated on
  real data). Fourth-moment ratio bound `λ1²≥tr(A⁴)/tr(A²)` via an
  improved, codegree-sum-based `tr(A⁴)` lower bound: *weaker* than the
  trivial bound, not stronger — confirmed on real data even using the
  true `tr(A⁴)`, not just the estimate. Finding of note: the trivial
  bound `2m/n` is already within ~0.2% of the true `λ_max` on every real
  graph checked, suggesting little room exists for *any* `λ_max`
  refinement at this degree/density profile. No-go; this spectral avenue
  (strengthening `λ_max` for the Turán route) is exhausted at the current
  level of established restrictions. See
  `research_log/0007-codegree-spectral-bound.md`.
- 2026-11-28 (R55-008): checked whether `ω(G),α(G)≤4` jointly (via
  `A+Ā=J-I`) force a contradiction. `λ_max` subadditivity + spectral
  Turán on both sides: no-go, margin ~10 (needed `<42`, got `≥51.91`
  at the achievable extremes), confirmed on real data as near-tight
  against the *wrong* (universal, non-Ramsey-specific) floor, not the
  Turán ceiling. Inertia subadditivity (`n_-(A)+n_-(Ā)≥42`): a correct
  but provably *universal* fact (true for every 43-vertex graph, not
  just Ramsey-free ones), so incapable of a Ramsey-specific contradiction
  by construction; Cvetković's inertia bound reproduces cycle 6's
  direction-mismatch when connected to `α,ω`. One thread left explicitly
  open, not forced to a verdict: whether `ω(G)=4` is forced (a `K_4`
  guaranteed to exist) in a way that moves the numbers via interlacing —
  judged to need its own separate feasibility pass, not a short
  derivation. **No-go overall; spectral methods built from this
  program's degree/codegree restrictions now judged exhausted across
  four cycles (0005-0008); recommend a non-spectral framework next.**
  See `research_log/0008-joint-spectral-feasibility.md`.
- 2026-11-28 (R55-008, widened to a survey per explicit instruction):
  gated four further candidates. Lovász theta product bound
  (`ϑ(G)ϑ(Ḃ)≥n`, unconditional — Knuth 1994, read directly): the useful
  eigenvalue direction (Lemma 24) requires `G` regular, which isn't
  established and which C1 is excluded from supplying — a missing-
  hypothesis no-go, not a numerical one. Nordhaus-Gaddum spectral-radius
  bound (Terpai): dominated by cycle 8's own tighter bound. Hoffman's
  *coloring* bound: wrong object (large χ doesn't force large ω). One
  thread left genuinely open rather than gated: recent (2025) small-
  `|λ_min|`-implies-near-disjoint-cliques structure theorems, not
  pursued to a verdict because their exact quantitative form wasn't
  confirmed within scope. See
  `research_log/0009-spectral-survey-joint-constraints.md`.
- 2026-11-28: closed cycle 9's one open thread (small-|λ_min| clique-
  forcing theorem, arXiv:2509.03490): fetched the real theorem, checked
  its exact numerical hypothesis against real data (|λ_min|≈6.1-6.6
  needed, actual ≈6.13-6.57 — needed ≤4.2, comfortably unmet). NO-GO,
  confirmed not speculative. **Spectral avenue now fully exhausted,
  zero open threads, across cycles 5-10.** See
  `research_log/0010-closing-entry4-spectral-exhausted.md`.
- 2026-11-28 (new campaign, non-spectral, per explicit task): built a
  minimal structural-restriction harness (`research/harness/`) for
  triangle/K4 distributions, per option 1 of cycle 10's three decision
  candidates. Proved a new unconditional `k=3` neighborhood-restriction
  lemma (item 6 above); checked exactly against the full 328-graph
  catalogue (tight, zero violations); audited McKay-Radziszowski 1997
  directly and found their only matching triangle-count table covers
  `n=23,24`, not the `n=18..24` this problem needs. NO-GO on the global
  combination, with the missing ingredient named precisely rather than
  left vague; two related hypotheses rejected at the feasibility gate
  for reducing to the same missing mechanism or an existing bound. See
  `research/campaigns/triangle-k4-distributions/REPORT.md` and
  `research_log/0011-triangle-k4-harness.md`.
- 2026-11-28 (H1 feasibility/leverage audit, per explicit task — no new
  campaign, no code): read the Gauthier-Brown HOL4 proof of `R(4,5)≤25`
  directly and found it fully kernel-checked (correcting this repo's
  earlier, looser characterization), but at a scale (828,857 ancestor
  theories, 9 machine-days on 512GB-1024GB-RAM servers) with no
  comparable Lean infrastructure and no HOL4-to-Lean proof translator —
  feasibility **low**, not a port. Confirmed discharging H1 would add
  **no new mathematical leverage**: every consequence (the `[18,24]`
  degree bound, `degree_tight_43`'s hypothesis count) is already
  available conditionally throughout this program since cycle 1;
  discharging it changes only the trust footnote, not what's derivable.
  **Decision: defer.** See `HYPOTHESES.md` H1 entry and
  `research_log/0012-h1-feasibility-audit.md`.
- 2026-11-28 (McKay-Radziszowski Conjecture 1 investigation, narrowly
  scoped, no new campaign infrastructure): confirmed the conjecture is
  **already proven** (Engström 2010, arXiv:1002.4304 — read directly,
  not from cycle 11's earlier unrelated fetch of the same paper);
  independently re-verified exactly on 1968 graphs (all 1252
  non-isomorphic graphs `≤7` vertices, 60 random, the full 656-graph
  catalogue+complements), zero violations. Checked: it does **not**
  simplify under `(5,5)`-freeness (no `K4` term to vanish), so it adds
  no new leverage once specialized — a materially larger version of
  cycle 11's literature gap (six under-studied motif families, not
  one). Byproduct: independently derived and verified a new,
  unconditional `m=4` specialization of the already-proven Theorem 2.2,
  which *does* collapse via the same `K4`-freeness fact this program
  already has (cycle 1) — flagged for a future cycle, not developed
  further here. See `research/campaigns/mr-conjecture-1/REPORT.md` and
  `research_log/0013-mr-conjecture-1.md`.
- 2026-11-28 (exploiting the m=4 Theorem 2.2 identity, cycle 1/3):
  **caught and corrected a real error** from cycle 13 — non-
  neighborhoods are not `K4`-free (only independent-4-set-free; checked
  directly against `Basic.lean`), so cycle 13's byproduct identity was
  wrong (`=0` should be `Σk4(nonN(v))≥0`). Derived a new unconditional
  lemma from the corrected identity: `(1/2)p(N(v))+(4/3)q(N(v)) ≤
  (d(v)/2)t(N(v))` (per-triangle combinatorics + cycle 11's triple
  bound). Combined with the conditional `[18,24]` degree bound, falls
  short of a contradiction by `0.75` (per `t(N(v))`) at `d=24` — real
  data shows a striking monotonic trend (positive at `d=19..21`,
  crossing to slightly negative at `d=22`) suggesting real margin at
  `d=23,24`, but this is `n=42` extrapolation, not `n=43` proof; no
  sharper bound was found despite two attempts. **Borderline result,
  not a clean no-go** — see `research/campaigns/
  theorem22-m4-specialization/REPORT.md` and
  `research_log/0014-theorem22-m4-cycle1.md` for the precisely scoped
  recommendation on any cycle 2.
- 2026-11-28 (exploiting the m=4 Theorem 2.2 identity, cycle 2/3, closed):
  narrowly re-scoped to cycle 1's own one open question — can the
  per-triangle bound be sharpened by ~15% at `d∈{22,23,24}`? Two hand
  attempts (merging pair-independent-sets; triangle-free+R(3,4)=9 bound
  on single-vertex-adjacent externals) found nothing that binds.
  Computational falsification then showed the bound is **exactly tight**
  on real data: a real triangle in a real `(5,5,42)`-free graph (`d=22`)
  meets it with equality, so no uniform sharpening can exist — a
  decisive negative result, not an absence of one. **Direction closed.**
  No cycle 3 run, per the agent-loop policy's stop-early rule. See
  `research/campaigns/theorem22-m4-specialization/REPORT.md` (cycle 2
  section) and `research_log/0015-theorem22-m4-cycle2-closed.md`.
- 2026-11-28 (edge-rooted structural restrictions, cycle 1, closed):
  audited the cycle-2 witness; it is correct (`19` is the budget `d−3`,
  `11` is the weighted bound). Proved an exact characterization: for an
  edge `uv`, `G` is `(5,5)`-free iff `G−{u,v}` is, plus five region
  conditions. So the only genuinely joint information is the `A–B` and
  `C–D` adjacency, constrained only by `G−{u,v}`. Summed over edges, these
  equal `4·#C4` and `#paws` exactly (closed subgraph-counting territory).
  This decomposition is the frame of Angeltveit–McKay's gluing method
  (see `0002`), not a new idea. No case eliminated; direction closed.
  See `research/campaigns/edge-rooted/REPORT.md` and
  `research_log/0016-edge-rooted-closed.md`.
- 2026-11-28 (rooted flag-algebra SDP, closed at gate): reproduced the
  Lidický–Pfender R(3,6) ≤ 18 bound (order 8) with an exact rational PSD
  certificate, using their generator, CSDP built from source, and a Python
  port of their rounding. Rooted (5,5,42) degree models, both sound
  against the catalogue: the root-blob encoding is trivially weak (deg ≤ 41,
  diluted root), and the neighbourhood-coloured encoding gives a certified
  d ≤ 35 at order 6. Order 7 is infeasible (≈78 GB). That's weaker than the
  known d ≤ 24 and far from 22. The R(4,5) calibration (≤ 29 at order 7)
  shows the relaxation lacks R(4,5)-level global information. See
  `research/campaigns/sdp-rooted/REPORT.md` and
  `research_log/0017-sdp-rooted-degree.md`.
- 2026-11-28 (neighbourhood structure and overlap compatibility, closed at
  gate): extracted the universally valid structure of R(4,5)=25 from
  McKay–Radziszowski 1995. All 27,552 real neighbourhoods pass. The
  uniqueness of the (3,5,13)-graph is confirmed on 6,072 real overlaps.
  Pairwise gluing is nearly unconstrained: mixed admissible pairs were
  40/40 compatible, with 2,080/2,080 gluings SAT, so the rigidity comes
  from the global remainder D. The candidate space at d ∈ [18,22] is
  10¹⁵–10¹⁹ (4,5,d)-types. See `research/campaigns/nbhd-overlap/REPORT.md`
  and `research_log/0018-nbhd-overlap-closed.md`.
- 2026-11-28 (catalogue reconstruction, closed): the 656-graph catalogue is
  *not* a complete classification; completeness is McKay–Radziszowski's
  open conjecture, and with non-extension it is equivalent to R(5,5)=43.
  Certified with DRAT (drat-trim) and cross-checked with two solvers:
  (1) none of the 656 has a (5,5)-free one-vertex extension (reproduces
  MR97); (2) the family is closed under deleting one vertex and
  re-extending (19,478 classes, 22,690 re-extensions, all known). So any
  (5,5,43)-graph shares no 41-vertex induced subgraph with a known graph,
  and the catalogue gives no handle on it. See
  `research/campaigns/catalogue-reconstruction/REPORT.md` and
  `research_log/0019-catalogue-reconstruction.md`.
- 2026-11-29 (global degree parity at n = 43, STOP): Theorem P (proved,
  given H1): a (5,5,43)-graph or its complement has a vertex of degree 22
  or 24. It follows from the handshake lemma, since 43 is odd and
  d ↦ 42 − d preserves parity. Hence R(5,5) ≤ 43 ⟺ (no vertex of degree
  24) ∧ (no vertex of degree 22); given C1, the degree-22 case alone
  suffices. The technique is prior art (MR95; Gauthier–Brown 2024,
  Lemmas 5–7). A degree-24 rooted SAT pilot went undecided after 900 s per
  instance (more than 10 CPU-years over the 352,366 R(4,5,24)
  neighbourhoods). The degree-22 case needs an R(4,5,22) census (≈10¹⁵
  graphs, never done). See `research/campaigns/parity-degree/REPORT.md` and
  `research_log/0020-parity-degree-stop.md`.
- 2026-11-29 (correction to the parity entry above): the "more than 10
  CPU-years" figure for the degree-24 case bounds only the naive SAT
  configuration that was piloted, not the problem; the real cost is
  unknown. The STOP verdict rests on the degree-22 case (no R(4,5,22)
  census; ≈10¹⁵ is an estimate). See `campaigns/parity-degree/REPORT.md` §8.
- 2026-11-29 (exclude degrees 18/24 at n = 43, pilot STOP): degree 18
  reduces to degree 24 by complementation. Strengthened encoding E1 has
  five proved cardinality bounds (S1 conditional on H1), validated at order
  42. Stratified pilot: 8 R(4,5,24) neighbourhoods × {E0, E1}, Kissat
  900 s, gave 16/16 UNKNOWN; across both pilots 0 of 13 neighbourhoods were
  decided. No measurable gain, no certificates, and no runtime distribution,
  so the workload is more than 10 CPU-years with no upper bound. The
  theorem "no vertex of degree 18 or 24" remains unproved. See
  `research/campaigns/extreme-degree/REPORT.md` and
  `research_log/0021-extreme-degree-stop.md`.
- 2026-11-29 (correction to the "What is NOT established" section): that
  section was written before cycles 0011–0021 and is stale where it says
  no SAT encoding, enumeration, LP or covering argument was attempted.
  Those cycles attempted SAT encodings with DRAT certificates (0019–0021),
  enumeration (0019), LP/SDP relaxations (0003, 0017) and neighbourhood
  gluing (0018). See the entries above. Its headline remains true:
  R(5,5) ≤ 43 has seen no progress.
- 2026-11-29 (𝔽₂ adjacency kernels, STOP): the kernel identities are
  correct but generic. The only Ramsey-specific consequence is that every
  kernel support has size at least 3. Real 41-vertex Ramsey graphs have
  supports of size 10–30, so the method cannot separate 43 from 41. See
  `research/campaigns/binary-kernel/REPORT.md` and
  `research_log/0022-binary-kernel-stop.md`.
- 2026-11-30 (cycle 0023, degree-24 computational route, STOP):
  - The edge-tail LP and interleaved pruning were rejected with reasons.
  - One-vertex grouping gains at most 34× (5,557,203 parents, exact).
  - First-level cube sampling on 3 R(4,5,24) neighbourhoods: 94/150 cubes
    UNSAT with DRAT certificates, 56/150 undecided at 300 s.
  - Censored lower bound: ≥ 1,257 CPU-days per neighbourhood; ≥ ~2 × 10⁶
    CPU-years for the degree-24 case. That is an Estimate.
  - "No vertex of degree 18 or 24" remains unproved.
  - See `research/campaigns/cube-estimate/REPORT.md` and
    `research_log/0023-cube-estimate-stop.md`.
