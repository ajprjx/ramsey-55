# Excluding degrees 18 and 24 in (5,5,43)-graphs: pilot, STOP

Starting commit `068cd9f`.

**Target (T18/24):** no (5,5,43)-graph has a vertex of degree 18 or 24.
This is a structural restriction, **not** R(5,5) ≤ 43. If proved, together
with the window 18 ≤ d ≤ 24 (from H1) it would give degrees in [19,23]. It
is **not proved** here.

## 1. Phase 1: audit of the existing encoding

The audit follows `SPEC.md` §1.

- The exact clauses (R5, R4W) and the sound W-row symmetry break carry over
  from `parity-degree`.
- Two of the brief's suggested constraints are already present:
  - "N(v) ∩ N(x) is K4-free" is **vacuous**, because it lies inside A,
    which is K4-free.
  - "The common non-neighbourhood of v and x has no independent 4-set (or
    3-set)" is **subsumed by R4W**.
- Aut(H) symmetry is **worthless at scale**: 341,171 of the 352,366
  graphs (96.8%) have trivial automorphism group, and the maximum order is
  48 (`countg --a`).
- The degree-18 case is the degree-24 case of the complement, so there is
  no separate universe. Only the complete R(4,5,24) catalogue is needed
  (352,366 graphs, SHA-256 `83ca4028…4fdd0`).

## 2. Phase 2: strengthened encoding E1

E1 = E0 + S1–S5, where each S is a cardinality bound proved in `SPEC.md` §2.

| | bound | source |
|---|---|---|
| S1 | degree window [18,24] for every vertex | R(4,5) ≤ 25 |
| S2 | \|N(w) ∩ A\| ≥ 7 | R(4,4) = 18 |
| S3 | \|N(w) ∩ W\| ≥ 4 | R(3,5) = 14 |
| S4 | codegree bound on edges of A | R(3,5) = 14 |
| S5 | common non-neighbourhood bound on non-edges of A | R(3,5) = 14 |

Validation (`validate_e1.py` → `validate_e1.json`) was done one order lower,
at 20 roots of 10 known (5,5,42)-graphs:

- The true graph satisfies E1 in 20/20 cases.
- When S4 is deliberately tightened by 2, 0/20 are satisfiable, so the test
  detects a wrong constraint.

## 3. Phase 3: bounded pilot

**Sample** (`select_pilot.py` → `pilot_selection.json`, seed 0). It is
stratified by group order and edge count:

- |Aut| = 48 and |Aut| = 36;
- e = 116, the minimum;
- e = 132, the maximum (E(4,5,24));
- asymmetric graphs with e = 120, 123, 123 and 127.

**Conditions.** Kissat 4.0.4, `--time=900`, on an Apple M5 (10 cores,
16 GB). The 8 runs of each encoding ran in parallel; E0 first, then E1.
Measurements come from `/usr/bin/time -l` (`pilot_results.jsonl`).

| index | stratum | E0 result | E0 CPU s | E0 RSS MB | E1 result | E1 CPU s | E1 RSS MB |
|---|---|---|---|---|---|---|---|
| 280891 | aut=48 | UNKNOWN | 856 | 159 | UNKNOWN | 860 | 167 |
| 342202 | aut=36 | UNKNOWN | 856 | 189 | UNKNOWN | 860 | 187 |
| 252846 | e=116 | UNKNOWN | 855 | 150 | UNKNOWN | 860 | 184 |
| 326185 | e=132 | UNKNOWN | 855 | 149 | UNKNOWN | 860 | 174 |
| 145115 | e=120 | UNKNOWN | 856 | 128 | UNKNOWN | 860 | 195 |
| 252420 | e=123 | UNKNOWN | 856 | 154 | UNKNOWN | 859 | 184 |
| 214687 | e=123 | UNKNOWN | 856 | 174 | UNKNOWN | 860 | 192 |
| 129895 | e=127 | UNKNOWN | 855 | 157 | UNKNOWN | 860 | 248 |

The earlier `parity-degree` pilot adds 5 more UNKNOWN results at 300–900 s.
Those were on the E0 encoding, on indices 0, 1, 88091, 176183 and 264274.
That makes **0 of 13 distinct neighbourhoods decided** within 15 minutes.

- **No UNSAT** results, so there are no DRAT certificates to produce. None
  is claimed.
- **No SAT** results, so there are no candidate graphs to check.
- Memory is small (≤ 250 MB) and is not the constraint.

## 4. Workload estimate

Neither encoding solved a single instance, so there is **no observed
runtime distribution** and no measurable E0→E1 speed-up.

- **Lower bound for these two configurations:** more than 352,366 × 900 s ≈
  **10 CPU-years**.
- **Upper bound:** none. The 13 decision times are all censored at the time
  limit, so the true scale (hours or more) is unknown.
- Even a 10× speed-up from untried techniques would still leave years of
  CPU time, with completely unknown variance.

## 5. Phase 4: decision, **STOP**

The gate required a substantial, reproducible reduction across the sample,
and none was observed. The encoding is not memory-heavy, but it is
expensive beyond the 15-minute horizon in every stratum. Following the
brief, I'm not launching an exhaustive run or expanding solver
infrastructure.

The levers left untried would all mean new infrastructure:

- cube-and-conquer, for example on the A-traces of two W-vertices;
- incremental or learned-clause sharing across the 352,366 instances;
- AM-style gluing along an edge between two degree-24 vertices.

None has evidence in its favour from this pilot.

**Classification.**
- Proved:
  - the reduction from degree 18 to degree 24;
  - soundness of S1–S5 (S1 uses H1);
  - soundness of the W-row symmetry break.
- Empirical:
  - 0/13 instances decided in ≤ 900 s;
  - E1 shows no measurable gain over E0;
  - 96.8% of R(4,5,24) has trivial automorphism group.
- Not proved: T18/24.

## 6. Reproduce

```
brew install kissat nauty; pip install python-sat
curl -O https://users.cecs.anu.edu.au/~bdm/data/r45_24.g6
python -I select_pilot.py r45_24.g6 > pilot_selection.json
python -I validate_e1.py 0; python -I validate_e1.py 2
python -I pilot.py r45_24.g6 pilot_selection.json E0 900 out.jsonl
python -I pilot.py r45_24.g6 pilot_selection.json E1 900 out.jsonl   # edit SP in pilot.py
```
