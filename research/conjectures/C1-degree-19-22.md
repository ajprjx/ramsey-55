# C1: every (5,5,42)-graph has degree in [19,22]

**Status: open.** Empirically true for all 656 known examples; no proof
found; natural proof route (excess-identity LP relaxation) tried and found
insufficient. No counterexample found either (none expected to be findable
at this session's scale — see "On adversarial testing" below).

## Precise statement

> For every graph `G` on a 42-element type with `G.CliqueFree 5` and
> `Gᶜ.CliqueFree 5` (i.e. every `(5,5,42)`-graph), every vertex `v` has
> `19 ≤ G.degree v ≤ 22`.

This is strictly tighter than the generic, already-proven bound `[17,24]`
for `n=42` (from `R(4,5) ≤ 25`, the same way `[18,24]` is proven for `n=43`
in `Upper43/Basic.lean`).

## Why it would move the frontier, if proved

Not directly — proving C1 does not by itself shrink the gap between 43 and
46. What it does, formalized unconditionally (no extra hypothesis beyond
C1 and H1) in `Upper43/DegreeBootstrap.lean`, `degree_tight_43`: **if C1
holds, every hypothetical `(5,5,43)`-graph has degree in `[19,22]` too** —
not the generic `[18,24]`. That's a real reduction in the search space any
subsequent structural or computational argument about `n=43` would face:
4 possible degree values instead of 7, and — because `[19,22]` is
symmetric around `21 = (43-1)/2`, unlike `[18,24]` — every vertex's degree
in `G` and in `Gᶜ` would land in the *same* range, a structural fact that
is not available from the generic bound alone, and that a case analysis
could potentially exploit before it even looks at specific neighborhoods.
It would not, on its own, make a gluing-style computation at n=43
tractable (that computation's cost comes from the *size* of the R(4,5,n)
catalogues it needs, not primarily the degree-class count), so the honest
claim is: real but modest leverage, not a shortcut past the ~80-CPU-year
wall documented in `research_log/0002`.

## Supporting data

Verified directly against the real 42-vertex catalogue, not a secondary
summary. Source: `users.cecs.anu.edu.au/~bdm/data/r55_42some.g6` (328
graphs; their 328 complements give the full 656). Decoded with networkx;
scripts in `research/data/`.

- `analyze_r55_42.py`: confirms, for all 328 graphs (and hence, by the
  complement symmetry, all 656):
  - All are genuinely `(5,5)`-free (max clique = 4, max independent set =
    4 — verified, not assumed).
  - Edge count: exactly 423 to 438 (matches McKay–Radziszowski 1997,
    Section 4, for the 328 with fewer edges than their complement: "The
    number of edges ranges from 423 to 430" — restricted to that half;
    423 to 438 is the range across all 656 including complements).
  - **Degree: exactly {19, 20, 21, 22} for every single graph** — minimum
    degree is always exactly 19, maximum always exactly 22, with no
    exceptions across all 328×42 = 13,776 vertex-degree observations.
  - Automorphism groups small (order 1 or 2 in a sample of 50), matching
    the paper's "212 have trivial automorphism group, the others have a
    single nontrivial involution" (for the 328-graph half).
- `excess_check.py`: confirms the McKay–Radziszowski/Angeltveit–McKay
  "excess identity" (`Σ_v [e(F_v^-) - e(F_v^+) - d(v)(n-2d(v))/2] = 0`)
  holds exactly (to floating-point precision, i.e. exactly zero) on real
  data, and gives real per-degree edge-count ranges for `e(N(v))` and
  `e(nonN(v))` observed across the 656 graphs.

## Primary-source confirmation that C1 is NOT an established theorem

McKay & Radziszowski, "Subgraph counting identities and Ramsey numbers,"
J. Combin. Theory Ser. B 69 (1997), verbatim (Section 4, on the known
(5,5,42)-graphs): *"For completeness, we give some information on the
known (5,5,42)-graphs... All the vertices have degrees between 19 and 22,
inclusive. The graphs themselves are available from the authors."* No
proof is given or implied; this follows a paragraph explicitly describing
the catalogue's completeness as a strong but unproven suspicion, backed by
exhaustive independent random-search methods converging on the same 656
graphs ("The fact that several independent processes... repeatedly find
only the known (5,5,42)-graphs leads us to strongly suspect that our
collection... is complete. It is not possible to put this belief on a
quantitative level").

## Attempted proof: excess-identity LP relaxation (failed to resolve C1)

The natural non-gluing route: bound `e(F_v^+)` and `e(F_v^-)` for a vertex
of degree `d` using the known exact extremal edge counts `e(4,5,n)` and
`E(4,5,n)` (from Angeltveit–McKay 2024, Table 1, for `n=17..24`), plug into
the excess identity, and check whether `d=17` or `d=18` (or `23`, `24`)
forces an arithmetic contradiction when summed over all 42 vertices.

Computed per-vertex term ranges `T_min(d), T_max(d)` for
`d = 17,...,24` (where `term_v = e(F_v^-) - e(F_v^+) - d(42-2d)/2`):

| d  | T_min | T_max |
|----|-------|-------|
| 17 | -3    | 51    |
| 18 | -8    | 48    |
| 19 | -13   | 48    |
| 20 | -17   | 45    |
| 21 | -17   | 45    |
| 22 | -24   | 37    |
| 23 | -8    | 48    |
| 24 | -3    | 51    |

Every range comfortably contains 0, and the ranges are wide enough (roughly
±40-50) relative to the 42-term sum that a single degree-17 or degree-18
vertex's term is easily absorbed by slack in the other 41 terms under this
crude relaxation. **This does not prove or disprove C1** — it shows that
this specific, easy approach (per-vertex range bounds from `E(4,5,n)`/
`e(4,5,n)` alone, no finer structural information) is too loose to decide
the question. This is itself informative: it's likely *why* the original
authors, who had every one of these exact numbers computed already for
other purposes, reported `[19,22]` as empirical rather than proving it —
the easy route doesn't work, and nothing sharper was pursued (or at least
published) because it wasn't needed for their own goal.

A real proof, if one exists, would need something structurally sharper
than this range arithmetic — plausibly specific facts about which
`(4,5,17)`/`(4,5,18)`/`(4,5,23)`/`(4,5,24)` graphs achieve near-extremal
edge counts, which edges back toward gluing-style specificity. Flagged as
open; not pursued further this cycle.

## On adversarial testing / counterexample search

Per the task brief: "computationally search for counterexamples" before
formalizing. Honestly scoped: searching for a genuine counterexample to C1
(a `(5,5,42)`-graph with degree outside `[19,22]`) is, at full rigor, a
search of the same character as the original 1990s catalogue-building
effort — not something this session's tooling can do at meaningful scale.
What *was* done: confirmed no counterexample exists among all 656 known
graphs (necessary, not sufficient), and confirmed the natural analytic
attempt to either prove or refute C1 (the LP relaxation above) is
inconclusive. C1 is reported as open, not as "tested and surviving" in the
strong sense the task brief asks for — this distinction matters and is why
`DegreeBootstrap.lean`'s main theorem takes C1 as an explicit,
undischarged hypothesis rather than treating it as established.
