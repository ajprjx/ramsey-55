# Campaign report: triangle/K4 distributions toward R(5,5) ≤ 43

**Scope:** per the task brief, restricted to new structural/combinatorial
restrictions from triangle and `K4` distributions in neighborhoods,
non-neighborhoods, and overlaps. Spectral methods (closed, cycles 5-10)
and gluing/SAT/enumeration (excluded throughout this research program)
were out of scope.

## 1. Harness

`research/harness/` — `g6.py` (self-contained graph6 decoder, no
networkx; exact `(5,5)`-freeness validation, triangle/K4 counts, triple-
common-neighborhood sizes) and `run_campaign.py` (one CLI entry point).
Reproducible command:

```bash
python3 research/harness/run_campaign.py research/data/r55_42some.g6
```

See `research/harness/README.md`.

## 2. Catalogue provenance and count reconciliation

`research/data/r55_42some.g6`, SHA-256
`067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb`, 328
graphs. The "328 vs 656" figures in this repository's prior docs are **the
same dataset**: 328 graphs plus their 328 (distinct, non-overlapping,
non-self-complementary) complements = 656. No discrepancy; full detail
and the exact checks performed in `CATALOGUE_PROVENANCE.md`.

## 3. Literature-overlap audit (narrowly scoped)

Fetched and read directly (`pdftotext`, not a secondhand summary) McKay &
Radziszowski, "Subgraph counting identities and Ramsey numbers," JCTB 69
(1997). Their **Table IV** ("Bounds on the Number of Triangles in
`(4,5,n,e)`-Graphs") is exactly the kind of fact this campaign's main
hypothesis needs — but it is computed **only for `n=23,24`**, built
specifically for their `R(4,6)≤41` proof (Theorem 5.1), not for the
`n=17..24` range a hypothetical `(5,5,43)`-graph's neighborhoods actually
have. Also checked Engström's "A proof of the McKay-Radziszowski subgraph
counting conjecture" (arXiv:1002.4304): a general Goodman-type identity
true for *every* graph (no Ramsey-specific content), not a triangle lower
bound for `(4,5,d)`-graphs — not useful here. No broader survey was
conducted, per instruction.

## 4. Hypotheses (full records in `HYPOTHESES.md`)

| ID | Statement | Verdict |
|---|---|---|
| H-T1 | Triangle `{v,x,y}` ⟹ `\|N(v)∩N(x)∩N(y)\|≤4`; hence `K4(G)≤Triangles(G)` | **NO-GO** — missing tool (no triangle-count lower bound exists for `(4,5,d)`-graphs at `d=18..22`); local lemma kept, proved, Lean-checked |
| H-T2 | Per-vertex variance refinement of H-T1 | Rejected at gate — same missing mechanism |
| H-T3 | Triple intersection over a non-triangle (cherry) | Rejected at gate — reduces to the existing edge-codegree bound (`≤13`) by trivial inclusion |

## 5. What is newly proved

`LeapsInBounds/Proofs/Upper43/TripleCommonNeighborhood.lean`:
`cliqueFree_tripleCommonNeighborhood`, `cliqueFree_compl_
tripleCommonNeighborhood`, `upperBound_two_five`, `card_
tripleCommonNeighborhood_le_4` — all unconditional, Lean-checked,
`[propext, Classical.choice, Quot.sound]` only, no `sorry`, no
`native_decide`. Disclosed in the file's own docstring as the natural
next member of an existing family (`Basic.lean` k=1, `CommonNeighborhood.
lean` k=2, this file k=3), not presented as a surprising discovery.

## 6. What is merely empirical

On the real 328-graph catalogue (not proof about `n=43`): H-T1's bound
(`≤4`) is **tight** — exactly 4 on every single graph, all 435,797
triangles checked exactly, zero violations. `K4(G)/Triangles(G)` ranges
`0.837`-`0.896`. This is informative context, not evidence the bound
generalizes to `n=43`, and not a substitute for the missing literature
ingredient identified in §3.

## 7. What was refuted

Nothing — no counterexample to `(5,5)`-freeness was found in the
catalogue (expected; it's the known, previously-validated dataset), and
no claim here was shown false. `R(5,5)=43` is not challenged by this
campaign's results.

## 8. What remains unresolved

The concrete missing ingredient named in §3 (triangle-count lower bounds
for `(4,5,d)`-graphs, `d=18..22`) is a specific, checkable open fact —
unlike the spectral program's more diffuse "no further ideas" conclusion.
If it were established (by whatever means — even just for the handful of
`d` values that occur most often in an extremal degree sequence), it
could be plugged directly into this cycle's identity
(`K4(G)≤Triangles(G)`, via `Triangles(G)=(1/3)Σ_v e(N(v))`) to test for a
contradiction. Real-data evidence (§6, ratio `0.84-0.90`) suggests this
is not a near-miss even so, but that is empirical about `n=42`, not a
proof the gap holds at `n=43`.

## 9. Does any claim have a credible path to ruling out 43 vertices?

**No**, for the same reason every other avenue in this research program
(cycles 1-10) has been reported honestly as not reaching that conclusion.
This campaign adds one genuinely new (to this program), unconditional,
Lean-checked local lemma, and closes off the three most natural non-
spectral triangle/K4-distribution ideas with specific, checked reasons —
real progress in the sense of eliminating directions precisely, not in
the sense of narrowing the gap to 43.

**Priority check:** mathematical validity and falsifiability were
maintained throughout (every claim checked exactly, against real data,
against primary sources read directly); the one surviving artifact
(the new Lean lemma) is reproducible and documented. No new structural
restriction toward a contradiction survived this cycle — reported
plainly, not dressed up as progress it isn't.
