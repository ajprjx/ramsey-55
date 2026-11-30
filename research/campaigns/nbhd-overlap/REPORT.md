# Neighbourhood structure and overlap compatibility (closed at the gate)

Starting commit `1c65453`. Phases 1–3 were run; Phase 4 was skipped because
its precondition failed, and Phase 5 failed. Tools: nauty `labelg` for
canonical forms, CaDiCaL via python-sat, catalogue `research/data/r55_42some.g6`.

**Prior-art note.** Phase 3, gluing two (4,5)-neighbourhoods along C and
filling the A–B edges, is the pointed-graph gluing step of
Angeltveit–McKay (`research_log/0002`). It was run here only as a bounded
leverage measurement.

## Phase 1 — structural content of R(4,5)=25

Source: McKay–Radziszowski, *R(4,5)=25*, J. Graph Theory 19 (1995)
(`users.cecs.anu.edu.au/~bdm/papers/r45.pdf`), and the Gauthier–Brown HOL4
proof (`research_log/0012`).

The proof's method is to split on a vertex x of a hypothetical
(4,5,25)-graph: N(x) is a (3,5,d)-graph, the non-neighbourhood is a
(4,4,24−d)-graph, and the two are glued with "collapsing rules" (MR95 §§2–4).

**Exact, independently justified restrictions on a (4,5)-free
neighbourhood H = G[N(v)] with d = |N(v)|.** All are **Proved**.

| # | Restriction | Justification |
|---|---|---|
| R1 | Every x ∈ H has deg_H(x) ≤ 13 and d−1−deg_H(x) ≤ 17 | N_H(x) is (3,5)-free and R(3,5)=14; non-N_H(x) is (4,4)-free and R(4,4)=18. In G this is exactly the edge codegree ≤ 13 and \|A\| ≤ 17 |
| R2 | e(H) ∈ [e⁻(d), E⁺(d)]: 18:[48,88], 19:[56,97], 20:[66,105], 21:[75,114], 22:[86,122], 23:[98,130], 24:[109,132] | MR95 Table 3. Lower bounds on e and upper bounds on E are proved there (LP or direct computation); the other ends come only from examples |
| R3 | \|C\|=13 ⇒ G[C] is the unique (3,5,13)-graph; \|C\|=12 ⇒ G[C] is one of exactly 12 graphs | MR95 Table 1 (complete enumeration) |
| R4 | \|A\|=17 ⇒ G[A] ≅ Paley(17) (unique (4,4,17)-graph); \|A\|=16 ⇒ one of 2 graphs | MR95 Table 1 |
| R5 | d=24 ⇒ H is in the complete R(4,5,24) catalogue (352,366 graphs per Angeltveit–McKay; MR95 had ≥350,904) | computational and certified, not hand-checkable |

**Not universal restrictions, so excluded:**
- the R₀(3,5,d) and R₀(4,4,k) subfamilies and Table 2's case split (MR95
  pp. 3–4): these are a proof-organisation choice, valid only for
  hypothetical 25-vertex graphs;
- the collapsing rules and interval pruning (MR95 §3): search machinery;
- Gauthier–Brown's d ∈ {8,10,12} splitting choice: also proof organisation.

**The scale fact that decides Phase 5** (MR95 Table 3, estimates for
12 ≤ n ≤ 22): |R(4,5,n)| ≈ 4.97×10¹⁸ (n=18), 1.46×10¹⁹ (19), 8.5×10¹⁸ (20),
5.5×10¹⁷ (21), 1.9×10¹⁵ (22), ~10¹¹ (23), ~3.5×10⁵ (24). The conditional
degree window [18,24] for a 43-vertex graph sits on the peak of this
distribution.

## Phase 2 — restrictions on all real neighbourhoods (`phase2_neighbourhoods.py`)

There are 656×42 = **27,552** instances. The brief's 28,032 doesn't match
656×42. Results:

- **0 violations** of R1 and R2. R4 never applies (max \|A\| = \|B\| = 13).
- R3 is confirmed on real data: **all 6,072** overlaps with \|C\|=13 fall in
  **1** isomorphism class, and all 30,694 overlaps with \|C\|=12 fall in
  exactly the **12** possible classes. *Empirical:* every (3,5,12)-graph
  occurs.
- Tightness: the internal-degree bound 13 is attained (9,426
  neighbourhoods). The lower bound d−18 and both edge bounds are never
  attained. Real edge counts sit well inside R2:
  - d=19: 81–90 vs [56,97];
  - d=20: 88–96 vs [66,105];
  - d=21: 91–101 vs [75,114];
  - d=22: 101–108 vs [86,122].
- *Empirical:* the real neighbourhoods fall into only **908 isomorphism
  types** (226 / 247 / 360 / 75 at d = 19 / 20 / 21 / 22). The admissible
  (4,5,d)-graphs number 10¹⁵–10¹⁹. The proved restrictions don't come close
  to explaining this thinness, and no proved restriction distinguishes real
  neighbourhoods beyond R1 and R3.

## Phase 3 — pairwise overlap compatibility

**(a) Rigidity of real gluings** (`phase3_gluing_backbone.py`, 40 random
real edges from G or its complement). All adjacencies except the A–B pairs
were fixed, and SAT was asked for completions with no K5 and no I5.

| mode | forced A–B pairs (min / mean / max) | completions |
|---|---|---|
| pair: W = {u,v}∪A∪B∪C (the two neighbourhoods only) | 0.000 / **0.149** / 0.737 | ≥ 2,000 in **40/40** |
| full: W = V (D also fixed) | 0.949 / 0.989 / 1.000 | unique in 15/40 |

**(b) Elimination rate of admissible non-real pairs**
(`phase3_mixed_pairs.py`). Side 1 is a real pointed neighbourhood
(G_i[N(u)], v) and side 2 is (G_j[N(v′)], u′) from a *different* graph, both
with \|C\|=13 (the most constrained case). They were glued along **every**
isomorphism of the overlap (52 = \|Aut\| of the (3,5,13)-graph), with A–B
left free.

Result: **40/40 pairs compatible, 2,080/2,080 gluings SAT**, and 5/5
controls SAT.

**Conclusion (Empirical):** in this regime, two admissible neighbourhoods
with matching overlap can essentially always be glued. The pairwise
condition eliminates nothing in the sample. The rigidity seen in real
graphs comes from the global remainder D (99% of the A–B pairs are forced
once D is fixed), not from the overlap of the two neighbourhoods. Nothing
was found that is stronger than \|C\| ≤ 13 and \|A\|,\|B\| ≤ 17 together
with R3/R4.

Limits: the experiment uses only the 908 real neighbourhood types, so it is
biased toward "nice" neighbourhoods, and only \|C\|=13 mixed pairs were
tested. A larger sample can't change the structural conclusion below.

## Phase 4 — skipped

Its precondition ("only if Phase 3 shows meaningful leverage") is not met.

## Phase 5 — feasibility decision: stop

| Condition | Status |
|---|---|
| Constraints mathematically justified | yes (R1–R5, sourced) |
| All real instances pass | yes |
| Pairwise/triple compatibility eliminates a substantial fraction | **no**: 0/40 mixed pairs eliminated; real pairs have ≥2,000 completions |
| Reduction beyond known size bounds | **no**: the only informative proved items are R1 (the known bounds) and R3 (uniqueness at \|C\|=12,13) |
| Tractable remaining representation | **no**: a neighbourhood-type model at d ∈ [18,22] ranges over 10¹⁵–10¹⁹ types (MR95 Table 3) |

**Precise reason for stopping.** The structural content of R(4,5)=25 that
is universally valid comes down to the per-vertex (3,5)/(4,4) split
(already in use) and the uniqueness of the extremal (3,5,12), (3,5,13),
(4,4,16) and (4,4,17) graphs. Gluing two admissible neighbourhoods along an
overlap is almost unconstrained at this order. The constraint that actually
binds is global (the remainder D), so a contradiction can't come from
pairwise or local neighbourhood compatibility. The global model that would
be needed ranges over 10¹⁵–10¹⁹ neighbourhood types. The R(5,5) ≤ 46 proof
coped with this using edge-count-restricted sub-catalogues and about 30
CPU-years. At 43 the degree window moves onto the peak of the (4,5,n)
distribution, which is the quantitative reason that method doesn't extend.

**Correction (2026-11-29).** The counts above follow McKay–Radziszowski
1995, Table 3. Angeltveit–McKay 2024 (arXiv:2409.15709, Table 1) give
updated statistical estimates:
- |R(4,5,20)| ≈ 8.57 × 10¹⁸;
- |R(4,5,21)| ≈ 5.6 × 10¹⁷;
- |R(4,5,22)| ≈ 1.8 × 10¹⁵;
- |R(4,5,23)| ≈ 9 × 10¹⁰.

None of the conclusions change.
