# Rooted flag-algebra SDP for the degree of a (5,5,42)-graph (closed at the gate)

Starting commit `53d4dc3`. This cycle tests the Lidický–Pfender
blow-up/flag-algebra method ([arXiv:1704.03592](https://arxiv.org/abs/1704.03592),
SIAM J. Discrete Math. 35 (2021)) on the conjecture C1 degree question.

## Tooling

- Authors' generator: `flag.cpp` from `http://lidicky.name/pub/ramsey/anc.zip`,
  used unmodified and not vendored here (its licence asks that derived
  work be released; nothing derived from it is redistributed). Compiled
  with `-DG_COLORED_EDGES=3` (red, blue, same-blob), plus
  `-DG_COLORED_VERTICES=2` for the rooted models.
- Solver: CSDP, built from source (`github.com/coin-or/Csdp`) against macOS
  Accelerate. It is single-threaded.
- Rounding: `roundcert.py`, an exact Python port of the authors' Sage
  rounding logic (Sage is not installed here). Each PSD block is rounded as
  `X̃ = BᵀDB`, with `B` and `D` rational and `D ≥ 0`, so `X̃` is exactly PSD
  by construction. The bound `min_H (c_H − Σ⟨A_H, X̃⟩ − Σλ_k g_k(H))` is
  then evaluated in exact rational arithmetic. Trust boundary: the
  generator's enumeration and flag-product coefficients are trusted, the
  same as in the original paper.

## Step 1: reproduction of a published bound

The target was R(K3,K6), blow-up model, order 8 (paper's appendix table:
1418 graphs, bound ⌊18.54⌋). Reproduced:

- CSDP: δ = 0.0569894.
- Exact rational certificate: δ ≥ 199457712959580709970099/3500000000000000000000000
  ≈ 0.05698792.
- So R(3,6) ≤ ⌊1/δ⌋ + 1 = ⌊18.5476⌋ = 18. This matches the paper and the
  true value. Order 6 gives δ ≥ 0.0522, i.e. a bound of ≤ 20.

## Step 2–3: the rooted models

Two encodings were tried. Both use blob colour 3 with the three blow-up
triangle rules, and forbid red K5 and blue K5 under any vertex colouring
(0 is the wildcard). Linear density constraints aren't supported by this
version of `flag.cpp` (the loader is commented out), so they are appended
to the SDP as nonnegative multipliers and included exactly in the
certificate.

**(a) Root-blob model** (`configs/R55root`, `rooted.py`). Vertex colour 2
marks the root's blob, and two marked vertices must share a blob.
Constraints: root-blob mass ≥ 1/42 and same-blob density ≤ 1/42 (the
one-sided versions). Encoding each equality as two opposite inequalities
made the multipliers blow up (≈1.4×10⁵) and CSDP failed with code 8.
Objective: the marked–unmarked blue pair density, i.e. the root's
non-degree.

| order | graphs | certified bound |
|---|---:|---|
| 6 | 1,583 | deg(root) ≤ 41 (trivial) |
| 7 | 11,426 | deg(root) ≤ 41 (trivial; CSDP code 8 at value ≈ 0) |

**(b) Neighbourhood-coloured model** (`configs/R55nbhd`, `nbhd.py`). This
works in G−v. Colour 1 is N(v) and colour 2 is non-N(v). Extra forbidden
configurations: a red K4 inside colour 1, a blue K4 inside colour 2, and a
same-blob pair with mixed colours (twins must agree on v). Constraint:
same-blob density ≤ 1/41. Objective: lower-bound the density of colour 2.

| order | graphs | certified bound |
|---|---:|---|
| 6 | 7,320 | non-N density ≥ 0.1448725 ⇒ **d(v) ≤ 35.06**, so d ≤ 35 (by complement symmetry, d ≥ 6) |
| 7 | 98,560 | not solvable here: CSDP's dense Schur complement needs ≈ 98,560²·8 B ≈ 78 GB |

## Step 4: falsification and implementation checks (all pass)

- Constraint-to-graph mapping: the SDP constant vector matches the
  objective density recomputed from every listed graph (0 mismatches at
  every order used).
- Soundness: real rooted blow-ups of all 656 catalogue graphs (328 plus
  complements) were sampled, with the root uniform over vertices and
  vertices drawn with replacement. Every sample was canonicalised and
  looked up in the generated family:
  - (a) at order 6, 13,120 uniform samples plus 13,120 root-forced
    samples, 0 missing; at order 7, 2,624 root-forced samples, 0 missing.
  - (b) at order 6, 13,120 samples, 0 missing.

  So no real configuration was excluded, and the bounds are sound for real
  graphs.
- Complement symmetry: family (a) is closed under red↔blue. Family (b) is
  closed under red↔blue together with N↔non-N (0 exceptions). It is not
  closed under red↔blue alone (268 exceptions), which is expected, since
  complementing swaps neighbours and non-neighbours.
- Every catalogue root has non-degree ≥ 19, consistent with the certified
  ≥ 5.94.

## Calibration (exact certificates, `calib45.sh`)

Unrooted R(4,5) blow-up relaxation: order 6 gives R(4,5) ≤ ⌊31.25⌋, and
order 7 gives R(4,5) ≤ ⌊29.09⌋. The paper's own order-9 figure (134,037
graphs) is ⌊28.31⌋, and the truth is 25. Their R(5,5) figure at order 8 is
⌊53.45⌋.

## Step 5: feasibility gate — fails

The gate condition was a strict gap below 23 at modest order that survives
rational reconstruction. The best certified result is d ≤ 35. That is
weaker than the d ≤ 24 already known from R(4,5) = 25, and the largest
solvable order is already reached.

**What the relaxation loses:**

1. **Single-root dilution (model a).** The root is a set of measure 1/42.
   Its neighbourhood structure enters only through flags that contain a
   root vertex, which carry O(1/42) weight. Flags without the root can't
   tell which vertices are its neighbours. So the relaxation is blind to
   the (4,5)-freeness of N(v), and the certified bound is exactly trivial
   at orders 6 and 7. Colouring every vertex by its relation to v
   (model b) fixes this.
2. **Too little R(4,5) content (model b).** A d ≤ 22 bound needs the
   relaxation to know at least that a (4,5)-free region on blobs of mass
   1/41 has at most 24 blobs. At order 6 it only knows ≤ 30, and even at
   the paper's order 9 only ≤ 27. The true R(4,5) = 25 needed full
   enumeration (McKay–Radziszowski), and the [19,22] range is a further
   global, catalogue-level fact. Neither is visible in ≤ 9-vertex
   subconfigurations at the precision needed.
3. **Exact finiteness.** The model enforces balanced blobs only on average
   (same-blob density = Σw²), not "every blob has mass exactly 1/41", and
   it has no integrality. Pseudo-solutions with uneven blob weights inside
   N(v) aren't excluded.
4. **Small-graph restrictions for enumeration** (the alternative outcome
   the paper mentions). These would describe near-extremal objects, which
   here are pseudo-objects at degree about 35. They say nothing about the
   d ≤ 24 regime real graphs live in, so they aren't useful here.

**Recommendation: stop this direction.** The machinery was reproduced
correctly, and both rooted models are sound and certified. But the
relaxation is about 13 vertices away from the target at the largest
feasible order, and it can't even recover the known R(4,5) consequence.
Getting to d ≤ 22 would need a relaxation that encodes R(4,5)-level
global information. That is the same kind of global input that every
closed direction in this program has run into.
