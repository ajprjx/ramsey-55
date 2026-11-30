# Encoding specification: degree-24 rooted instances

**Target theorem (T18/24).** No (5,5,43)-graph has a vertex of degree 18 or
24.

This is a structural restriction. It is **not** a proof of R(5,5) ≤ 43.

## 0. Reductions

**Degree 18 reduces to degree 24 (Proved).** Ḡ is a (5,5,43)-graph whenever
G is, and d_Ḡ(v) = 42 − d_G(v). So G has a degree-18 vertex exactly when Ḡ
has a degree-24 vertex. Hence T18/24 ⟺ (no (5,5,43)-graph has a degree-24
vertex). No separate neighbourhood universe is needed for degree 18.

It is the complement of the R(4,5,24) universe: the non-neighbourhood of a
degree-18 vertex is a (5,4,24)-graph.

**Neighbourhood universe (Proved via the literature).** If d(v) = 24, then
A := G[N(v)] is K4-free with α ≤ 4, so A ∈ R(4,5,24).

- McKay's file `r45_24.g6` has 352,366 graphs, SHA-256 `83ca4028…4fdd0`.
- The count equals the complete catalogue reported by Angeltveit–McKay
  (arXiv:2409.15709 §1, 3.1; completing McKay–Radziszowski 1995).
- **Trust boundary:** completeness of this catalogue is a published
  computational result, used as is.

Each instance asks whether there is a (5,5,43)-graph with N(v) inducing A.
UNSAT for all 352,366 graphs proves T18/24.

## 1. Variables and exact clauses (E0, unchanged from `parity-degree`)

- Vertices: A = {0..23} (edges fixed), W = {24..41} (the non-neighbours of
  v), and v = 42.
- Variables: x_{ij} for every pair meeting W, 585 in all.

Clauses:

- **(R5)** Every 5-set S ⊆ A ∪ W with S ∩ W ≠ ∅ is neither a clique nor
  independent. A clause is emitted only when S ∩ A is a clique (respectively
  independent) in A; otherwise it is already satisfied.
- **(R4W)** No 4-set of W is independent, since together with v it would
  form an I5.

*Exactness.* The only 5-sets not covered are:

- subsets of A: fine, because A ∈ R(4,5);
- 5-sets containing v and at least one vertex of A: these are mixed, since
  v ~ A and v ≁ W;
- v ∪ 4 vertices of A: K4-free and α(A) ≤ 4 keep these mixed;
- v ∪ 4 vertices of W: covered by R4W.

The validation in `parity-degree` showed 12/12 roots accepted and 360/360
flips classified correctly.

**Constraints from the brief that are already implied (no clause added).**

- K4-freeness of N(v) ∩ N(x) for x ∈ W is vacuous: N(v) ∩ N(x) ⊆ A, which
  is K4-free.
- "The common non-neighbourhood of v and x has no independent 4-set" is
  subsumed. That set is W ∖ N[x], and an independent 3-set there plus x is
  an independent 4-set in W, excluded by R4W. The stronger statement
  "α ≤ 2" is likewise R4W.

**(SB) Symmetry breaking (Proved sound).** Every constraint is invariant
under permutations of W, because A and v are fixed. Relabel W so that the
0/1 vectors (x_{a,w})_{a∈A}, compared lexicographically in the fixed column
order, are non-decreasing in w. A sorting permutation always exists, so
every solution has a relabelled copy satisfying SB.

The encoding uses an equal-prefix chain: with e_p meaning "the prefix is
equal so far", the clauses are e_0, ¬e_p ∨ ¬a_p ∨ b_p, and
e_p ∧ (a_p ↔ b_p) → e_{p+1}. A solver can always set e_{p+1} false once the
prefix differs, so the projection is exactly "a ≤lex b".

**Aut(A) symmetry is not used.** `countg --a` over the catalogue gives
|Aut| = 1 for 341,171 graphs (96.8%) and |Aut| ≤ 48 for all of them. The
possible gain is at most a factor of 48 on a handful of instances, so it was
not implemented.

## 2. Strengthening (E1 = E0 + S1–S5)

Each constraint is a cardinality bound that the R5/R4W clauses already
imply semantically. They are added only to improve propagation, so they
change nothing about the meaning of SAT or UNSAT. The bounds are encoded
with pysat's sequential counter. In S4 and S5, auxiliary variables are
defined by full equivalences z ↔ (p ∧ q) and z ↔ ¬(p ∨ q).

| | constraint | proof | dependency |
|---|---|---|---|
| S1 | 18 ≤ deg_G(u) ≤ 24 for all u ≠ v | N(u) ∈ R(4,5) and the non-neighbourhood ∈ R(5,4) | **R(4,5) ≤ 25** (MR95; HOL4 by Gauthier–Brown 2024; *not* in this repo's Lean, hypothesis H1) |
| S2 | \|N(w) ∩ A\| ≥ 7 for w ∈ W | A ∖ N(w) is K4-free; an independent 4-set there plus w is an I5, so it is a (4,4)-graph with ≤ 17 vertices | R(4,4) = 18 (Greenwood–Gleason 1955) |
| S3 | \|N(w) ∩ W\| ≥ 4 for w ∈ W | C = W ∖ N[w] is the common non-neighbourhood of the non-edge vw. An independent 3-set in C plus v, w is an I5, and C is K5-free, so \|C\| ≤ 13 = 17 − \|N(w) ∩ W\| | R(3,5) = 14 (Lean-proved, H3) |
| S4 | \|N(a) ∩ N(b) ∩ W\| ≤ 12 − \|N_A(a) ∩ N_A(b)\| for edges ab of A | N(a) ∩ N(b) is triangle-free (a triangle plus a, b is a K5) and α ≤ 4, so it has ≤ 13 vertices; it contains v and N_A(a) ∩ N_A(b) | R(3,5) = 14 |
| S5 | \|C_A\| + \|C_W\| ≤ 13 for non-edges ab of A, where C is the common non-neighbourhood | an independent 3-set in C plus a, b is an I5, and C is K5-free; v ∉ C since v ~ a, b | R(3,5) = 14 |

The encoder is generic in \|A\| and \|W\|, using the bounds \|A\| − 17 and
\|W\| − 14 in S2 and S3, so it can be validated one order lower.

**Consequence for the theorem's statement.** A proof that uses E1 is
conditional on R(4,5) ≤ 25, through S1. A proof that uses E0 or E0 + S2–S5
needs only the R(4,5,24) catalogue (which presupposes nothing beyond its
own computation), R(4,4) = 18, and R(3,5) = 14. T18/24 is meaningful
without H1, so S1 is measured separately.

**Validation (`validate_e1.py` → `validate_e1.json`).** At order 42 (N = 41)
the encoder was rooted at 20 vertices of 10 known (5,5,42)-graphs. W was
pre-sorted by A-trace, which SB requires, and the true assignment was
forced as units.

- E1 is satisfiable in 20/20 cases, so no added constraint excludes a real
  Ramsey graph.
- Mutation check: tightening S4 by 2 makes 20/20 unsatisfiable, so the test
  is sensitive.

## 3. Certificates

For any UNSAT result, the run is repeated with a DRAT proof (Kissat binary
DRAT) and checked with drat-trim. The CNF is regenerated deterministically
from `encode.py` and its SHA-256 recorded. The checked claim is "CNF
unsatisfiable". Getting from that to "no (5,5,43)-graph with N(v) ≅ A"
relies on the proofs in §§1–2.
