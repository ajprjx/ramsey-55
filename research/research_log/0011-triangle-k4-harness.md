# Research log 0011 — structural harness: triangle/K4 distributions

**Starting commit:** `d2be44d`. Per the explicit task brief, this cycle
leaves the spectral family entirely (closed, cycles 5-10) and builds a
minimal harness for triangle/K4-distribution restrictions — option 1 of
the three decision candidates logged at the end of cycle 10.

## 1. Repository audit (before coding)

Read `PROOF_STATE.md`, `HYPOTHESES.md`, `README.md`, all ten prior
research logs, the two conjecture files, and the existing Lean files
(`Basic.lean`, `CommonNeighborhood.lean`, `CommonNonNeighborhood.lean`,
`H3Discharge.lean`) before writing anything. Confirmed via direct Python
check (not assumed) that the catalogue's "328 vs 656" figures describe
one dataset, not two (`CATALOGUE_PROVENANCE.md`). Treated C1 and H1 as
not-to-be-assumed, per instruction — and found neither was needed: the
new lemma this cycle produces is unconditional on both.

## 2. Hypothesis generation and the key observation

The existing local-restriction family in this repo has a visible
pattern: `Basic.lean` restricts at a single vertex (`k=1`: `N(v)` is
`(4,5)`-free), `CommonNeighborhood.lean` restricts at an edge (`k=2`:
`N(a)∩N(b)` is triangle-free). The natural next step — `k=3`, a
triangle's triple common neighborhood — had not been taken. Checking it
by hand (three applications of the same `CliqueFreeOn.of_succ` machinery
already in the repo) gives: the triple intersection has **no edge at
all** (`CliqueFreeOn` at `n=2`), hence, combined with the global
`Gᶜ.CliqueFree 5`, size `≤4`. This is H-T1. Two adjacent ideas (H-T2:
variance across vertices; H-T3: the same intersection for a non-triangle
"cherry") were gated and rejected quickly — full records in
`research/campaigns/triangle-k4-distributions/HYPOTHESES.md`.

## 3. The global consequence and its missing ingredient

Summing H-T1's bound over all triangles double-counts `K4`s by their 4
faces: `4·K4(G) = Σ_{triangles}|triple common nbhd| ≤ 4·Triangles(G)`,
i.e. `K4(G)≤Triangles(G)`. For this to contradict anything, a *lower*
bound on `K4(G)` is needed — equivalently, on `Σ_v T(G[N(v)])`, the
triangle count *within* each neighborhood (since `K4(G) =
(1/4)Σ_v T(G[N(v)])`).

**Literature check, direct not secondhand:** fetched McKay &
Radziszowski 1997 (`pdftotext` on the real PDF) specifically for this.
Their Table IV computes exactly this kind of triangle bound for
`(4,5,n,e)`-graphs — **but only for `n=23,24`**, built for their own
`R(4,6)≤41` proof, not for the `n=17..24` range a `(5,5,43)`-graph's
neighborhoods have. Checked whether a generic (non-Ramsey-specific)
triangle lower bound could substitute: Goodman's classical bound
(`T(H)≥e(4e-n²)/3n`) is **vacuous** at `N(v)`'s density (roughly
half-density, right at the point where Goodman's bound gives `0`,
since bipartite graphs achieve the same edge count with zero
triangles). So no lower bound on `K4(G)` is available from any source
checked, and deriving a new one (McKay-Radziszowski-style, for
`d=18..22`) is itself a substantial extremal-graph-theory undertaking,
out of this cycle's scope.

## 4. Computational validation (exact, not sampled)

`research/harness/` (self-contained graph6 decoder, no networkx;
`run_campaign.py` as the one CLI entry point) ran exactly over all 328
catalogue graphs, all 435,797 triangles:

- H-T1's bound: **zero violations**, tight (exactly 4) on every graph.
- The identity `4·K4(G)=Σ_{triangles}|triple common nbhd|`: confirmed
  exactly via two independent code paths (an `assert` in
  `run_campaign.py`, never triggered).
- `K4(G)≤Triangles(G)`: holds on all 328/328; the real ratio
  `K4(G)/Triangles(G)` is `0.837`-`0.896` — comfortably below `1`, so
  even a hypothetical sharp lower bound on `K4(G)` would need real
  margin to close this, not just exist.

## 5. Lean formalization

`LeapsInBounds/Proofs/Upper43/TripleCommonNeighborhood.lean`:
`cliqueFree_tripleCommonNeighborhood`, `cliqueFree_compl_
tripleCommonNeighborhood`, `upperBound_two_five` (proved directly, no
porting needed — trivial fact), `card_tripleCommonNeighborhood_le_4`.
Built clean on the first attempt (checked in `/tmp/ramsey42proof`
before copying into the repo); `#print axioms` on all three:
`[propext, Classical.choice, Quot.sound]` — no `sorry`, no
`native_decide`. Full repo `lake build` (1247 jobs) still passes after
adding the file.

## 6. Decision: NO-GO on the global combination, one new lemma kept

Matches this program's established evidentiary standard: the local
lemma is real, unconditional, Lean-checked, and disclosed as the
natural extension of an existing pattern rather than a surprising
discovery. The global combination fails for a *specific, named* reason
(a concrete literature/derivation gap, not "no further ideas") — a
sharper kind of no-go than most of cycles 5-10's. H-T2 and H-T3 were
rejected at the feasibility gate without full development, per
instruction not to spend budget re-deriving a blocked mechanism.

## 7. Next step — not decided unilaterally

Per the brief's completion criterion: no new structural restriction
toward a contradiction survived this cycle, so the honest report is
that plainly, not a forced pivot to a tenth hypothesis. Two live,
concrete candidates for a future cycle (distinct from this program's
prior "pick a new framework" junctures, because each names a specific,
checkable missing fact rather than a vague direction):

1. **Attempt the missing triangle-count lower bound directly** for
   `(4,5,d)`-graphs, `d=18..22` — the one concrete gap this cycle
   identified. Likely hard (McKay-Radziszowski needed dedicated
   computation even for `d=23,24`), but well-defined or disprovable,
   not speculative.
2. **Treat this program's local-restriction toolkit (degree, codegree,
   now triple-codegree) as likely saturated** at the unconditional
   level without new input data, and decide whether the next cycle
   should instead attempt to discharge H1 (`R(4,5)≤25` in Lean) — the
   load-bearing gap `HYPOTHESES.md` has flagged since cycle 1 as
   possibly the higher-value target in its own right.

See `research/campaigns/triangle-k4-distributions/REPORT.md` for the
full deliverable.
