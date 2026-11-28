# Research log 0002 — reading Angeltveit–McKay in full, not just the abstract

**Date:** 2026-11-28
**Task:** per 0001's own recommendation — read the actual proof method of the
R(5,5)≤46 paper (arXiv:2409.15709) closely enough to judge whether its
machinery is a sane target for a from-scratch Lean/computational effort,
before building any LP/SAT/enumeration scaffolding.

## What the paper actually says (verified via `pdftotext` on the real PDF,
not a secondhand AI summary — a first WebFetch pass on this exact paper
produced a summary with invented terminology ("pointed neighborhood graph
Γ(v)", a generic pseudocode block) that does not appear in the real text;
discarded, logged here as a caution for future cycles: verify technical
papers by direct extraction, not by trusting one summarization pass)

**The real method**, Section 2: pick an edge `{a,b}`. `a`'s neighbourhood
`H` and `b`'s neighbourhood `G` (both in `R(4,5)`, matching exactly the
degree-bound lemma proved in cycle 0001) overlap in `K = G ∩ H`-ish
(formally `G_a^+ ≅ H_b^+`). `L` is everything adjacent to neither. They
build a *database* of compatible "pointed graph" pairs `{(G,a),(H,b)}`
(theory + computation), then for each pair determine every way to "glue"
— fill in edges between the non-overlapping parts `A` and `B` — without
creating a `K_5` or independent 5-set, using an actual SAT solver (Glucose,
cross-checked with Kissat) on millions of overlap configurations.

**The real scale** (Section 1, their own numbers):
- Complete catalogue of `R(4,5,24)`: 352,366 graphs (needed again from [1]).
- `R(4,5,23,e≥119)`: 332,778 graphs — "the second most time-consuming part
  of the project," ~5 years of CPU time just for this one census.
- Full census of all the needed `R(4,5,n,e≥e0)` catalogues: **~15 years of
  CPU time**. Gluing them along edges: **another ~15 years**. Independent
  replication by the second author with deliberately different code: **~50
  more years**. **Total: roughly 80 CPU-years**, for the single step from
  48 to 46.
- In the SAT phase alone: ~12 million overlap configurations, 5.6 million
  handed to Glucose, 15,248 satisfiable survivors needing a second phase,
  17 surviving that needing a third.

**The authors' own conclusion** (Section 8, verbatim): *"We believe that
future improvements to the upper bound on R(5,5) will need new theoretical
insights, as an excessive amount of computer time would be required to
apply the same method."*

## Discovered

This is decisive, not incremental. It isn't that "scaling up the same
approach toward 43 would be hard" — the people who just spent a combined
~80 CPU-years getting from 48 to 46 are on record saying that extending
*their own method* further is impractical without a genuinely new
mathematical idea, one that doesn't currently exist in the literature. The
task brief's §3.C toolset (SAT solvers, LP, graph canonicalization) is
exactly what they already used; more of it, aimed the same way, is not
expected by its own authors to reach 43.

## What this means for the research program

Building LP/SAT/enumeration scaffolding (`engine/lp`, `engine/sat`,
`engine/enumeration`) to mimic or extend this method would be producing
activity, not progress, per the task brief's own §9 standard — the primary
source has already told us where that road ends. Continuing to formalize
*pieces* of Angeltveit–McKay's existing argument in Lean (e.g. porting the
excess identity, or eventually the `R(4,5)≤25` dependency from
`HYPOTHESES.md`) remains honest, valuable work — it's machine-checking an
established result, not claiming new mathematical progress — but it is
categorically different from, and should not be confused with, working
toward `R(5,5)≤43` itself. No "new theoretical insight" is something that
can be scheduled or manufactured by running more of the same kind of search
harder.

## Unresolved

Everything from 0001, unchanged. Additionally now flagged: the
`research/upper-43` branch name and mission framing both presume the
Angeltveit–McKay-style route is the way forward. Per this cycle's finding,
that presumption should be revisited with the user before any further
infrastructure is built.

## Next task

Not selected unilaterally — this is a decision point for the human
collaborator, not something to push through alone. Candidates, ranked by
what's actually achievable with available resources:
1. Formalize `R(4,5) ≤ 25` in Lean (real, bounded, independently valuable;
   does not require solving R(5,5); still a serious undertaking — Gauthier–
   Brown's HOL4 proof is the closest existing blueprint).
2. Stop here and document the negative result clearly (which this log
   entry does) rather than manufacture further activity.
3. Look for a genuinely different mathematical angle outside the
   gluing/LP/SAT family entirely — low probability of success, flagged
   honestly as such, not a concrete plan.

## Resource usage

One paper read in full via direct PDF text extraction (not secondhand
summary) after catching a bad first-pass summary. No new Lean code, no
compute beyond the earlier cycle's `lake build`.
