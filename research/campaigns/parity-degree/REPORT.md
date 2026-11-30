# A global obstruction at n = 43: degree parity, and what it leaves

Starting commit `b097e5e` (`research/upper-43`, in sync with `origin`).
`FormalCommons/ramsey` HEAD `4b08838` (read only; it contains no degree-parity
lemma for Ramsey graphs, only the `Stars.lean` regular-graph parity
construction).

## 1. Audit (verified against files, not summaries)

- Lean, proved: `R(3,5) ≤ 14` (H3 discharged), the common-neighbourhood
  lemmas in `Proofs/Upper43/`, and `R(5,5) ≥ 43` (Exoo witness).
- Lean, conditional: `degree_le_24` and `degree_tight_43`
  (`Proofs/Upper43/DegreeBootstrap.lean:54`) take `Ramsey.UpperBound 4 5 25`
  (H1) as a hypothesis, and `degree_tight_43` additionally takes C1 (H2).
- Closed campaigns 0004–0019 cover everything listed as closed in the brief.
  No report in the repository uses a parity or handshake argument; the only
  hit is the edge-count handshake in `research_log/0003`.
- The 656 known (5,5,42)-graphs are not a proven complete catalogue
  (`campaigns/catalogue-reconstruction/REPORT.md` §1).

## 2. Literature and novelty

- **McKay–Radziszowski 1995** (R(4,5)=25) excluded the case "every vertex
  has degree 11" because the degree sum would be odd. Source: as quoted in
  Gauthier–Brown, §3.
- **Gauthier–Brown 2024**, *A formal proof of R(4,5)=25* (arXiv:2404.01761),
  Lemmas 5–7 and §8. They generalised that parity step: a (4,5,25)-graph has
  a vertex of **even** degree, so only splitting degrees d ∈ {8,10,12} need
  gluing. Even so, the remaining gluing still produced roughly a petabyte of
  DRAT proofs.
- **Angeltveit–McKay 2024**, *R(5,5) ≤ 46* (arXiv:2409.15709). The method
  glues (4,5,24) and (4,5,23, e ≥ 119) neighbourhoods along an edge, taking
  about 80 CPU-years. §8 says new theoretical insight is needed. Their text
  contains no parity argument; at n = 46 the order is even, so parity gives
  nothing there.

**Novelty verdict.** The parity reduction below is the Gauthier–Brown
argument transplanted to (5,5,43); the transfer is immediate. I found no
place where it is stated for R(5,5) at n = 43, but it is **not a new
technique**. Its genuine merit is that it is the one standard global
constraint that is vacuous at 42 (an even order) and non-vacuous at 43.

## 3. Candidate theorem and the complete implication chain

**Theorem P (Proved, conditional only on H1: R(4,5) ≤ 25).** Let G be a
graph on 43 vertices with ω(G) ≤ 4 and α(G) ≤ 4. Then G or its complement
Ḡ has a vertex of degree 22 or 24.

*Proof.*
1. N(v) is a (4,5)-graph and the non-neighbourhood is a (5,4)-graph, so by
   H1, d(v) ≤ 24 and 42 − d(v) ≤ 24. Hence 18 ≤ d(v) ≤ 24.
2. By the handshake lemma the number of odd-degree vertices is even. Since
   43 is odd, some vertex v has even degree, d(v) ∈ {18, 20, 22, 24}.
3. d_Ḡ(v) = 42 − d_G(v), which has the same parity. Moreover 18 ↔ 24 and
   20 ↔ 22 under this map.
4. Ḡ is also a (5,5,43)-graph. ∎

**Chain to R(5,5) ≤ 43.** By Theorem P,

  R(5,5) ≤ 43 ⟺ (L24) ∧ (L22), where

- **(L24)** no (5,5,43)-graph has a vertex of degree 24;
- **(L22)** no (5,5,43)-graph has a vertex of degree 22.

The forward direction is trivial. Conversely, a (5,5,43)-graph G would give
a graph (G or Ḡ) with a vertex of degree 22 or 24, which contradicts L22 or
L24. In particular the central cases 19, 21 and 23 never have to be handled
as splitting degrees.

Under C1 (conjectural) one gets more: every G − v has degrees in [19,22],
which forces d_G ∈ {20,21,22}. Then L22 alone suffices. That version is
**Conditional on C1** and is recorded only for completeness.

## 4. Tests

**Encoding** (`rooted_sat.py`). This is an exact CNF for "∃ a (5,5,43)-graph
with N(v) ≅ A". The variables are the 585 pairs meeting the 42 − |A|
non-neighbours. The clauses forbid K5 and I5 in every 5-set that meets W, and
forbid an independent 4-set inside W, since together with v it would be an
I5. `sb.py` adds a provably sound symmetry break: W-rows are
lex-non-decreasing on the fixed A-columns, which only chooses an ordering of
the interchangeable set W.

**Validation** (`validate_encoding.py` → `validate_encoding.json`). The
validation uses the same encoder one order lower, rooted at 12 vertices of 6
known (5,5,42)-graphs.
- The true assignment satisfies every clause in 12/12 cases.
- 360 random 1–2-pair flips were tested. Clause satisfaction agrees with an
  independent K5/I5 search in 360/360 cases. 356 of the flips create a K5 or
  I5, and all 356 are rejected. The other 4 are correctly accepted.

**Key-premise test: is L24 tractable?** The R(4,5,24) catalogue
(McKay, `r45_24.g6`) has 352,366 graphs, SHA-256 `83ca4028…4fdd0`, and the
count matches AM24. I ran Kissat 4.0.4 on degree-24 instances
(`pilot.sh` → `pilot_results.txt`):

| instance (catalogue index) | symmetry break | limit | result |
|---|---|---|---|
| 0 | none | 300 s | UNKNOWN |
| 0 | W-row order | 600 s | UNKNOWN |
| 1, 88091, 176183, 264274 | W-row order | 900 s each (4 in parallel) | UNKNOWN ×4 |

None of the 6 runs on 5 distinct neighbourhoods was decided, so the time
per instance is more than 900 s.

**L22.** The neighbourhood class R(4,5,22) has never been catalogued. The
program's working estimate is about 10¹⁵ graphs (`nbhd-overlap/REPORT.md`).
AM24 needed 5 CPU-years for the edge-restricted R(4,5,23, e ≥ 119) alone.
Nothing in the program forces high edge counts at n = 43: the
excess-identity check in `research_log/0003` found 40–50 units of slack per
vertex. There is also no census of R(4,5,22) at *any* edge range to fall
back on. Whether an AM-style LP could restrict the edge count at n = 43 was
not computed here. It would not remove the census requirement.

**Catalogue (n = 42).** Parity puts no restriction on 42-vertex graphs,
because 42 is even. This is consistent with the 656 known graphs, so the
test cannot be passed vacuously. It is exactly the 43-vs-42 distinction the
brief asks for, but it acts only on which splitting degree must exist.

## 5. Feasibility gate

1. *Contradiction on success:* L24 ∧ L22 ⇒ no (5,5,43)-graph, i.e.
   R(5,5) ≤ 43 (given H1).
2. *Smallest test of the key premise:* single degree-24 rooted SAT
   instances (done; table above).
3. *Cost:*
   - L24: at least 352,366 × (more than 900 s) ≈ **more than 10 CPU-years**.
     This is a lower bound; the true per-instance time is unknown, and
     AM-style overlap gluing would be needed to make it work.
   - L22: needs an R(4,5,22) census. With about 10¹⁵ graphs this is
     **out of reach by many orders of magnitude**.
4. *Falsifier:* the route fails if L22 can only be reached by enumerating or
   covering R(4,5,22), and no census of it exists at any edge range. Both
   hold, so the approach is falsified as a route.
5. *Stopping condition:* met.

## 6. Verdict: **STOP**

- **Proved:** Theorem P, given H1. Its technique is prior art (MR95,
  Gauthier–Brown 2024), transferred to (5,5,43).
- **Conditional:** given C1, only L22 is needed.
- **Empirical:** degree-24 rooted instances are not solved by Kissat within
  15 minutes.
- **Not achieved:** no new universal restriction beyond Theorem P, and no
  contradiction.

Parity is a real global constraint that separates 43 from 42, but it only
chooses *which* local case must be glued. The case it leaves, d = 22, sits in
the middle of the degree window, exactly where the neighbourhood classes are
astronomically large. That is the same wall every closed campaign hit. No
formalization was undertaken, because Phase 6 requires leverage first.
Theorem P would be a ~30-line Lean lemma on top of `degree_le_24`. It can be
added on request, but it advances nothing by itself.

## 7. Reproduce

```
brew install kissat; curl -O https://users.cecs.anu.edu.au/~bdm/data/r45_24.g6
python -I validate_encoding.py      # needs python-sat
./pilot.sh                          # edit SP= to your paths
```

## 8. Correction (added 2026-11-29, after review)

§5 item 3 calls "more than 10 CPU-years" a lower bound for L24. That is too
strong. The figure is 352,366 × 900 s, and it bounds only **this**
configuration: a naive rooted encoding, a row-order symmetry break and plain
Kissat. A better method could solve each instance far faster. Examples are
cardinality and degree-window constraints on W, stronger symmetry breaking,
cube-and-conquer, or AM-style gluing along an edge between two degree-24
vertices. So the true cost of L24 is **unknown**, not bounded below. The
STOP verdict does not depend on this. It rests on L22, which needs an
R(4,5,22) census; ≈10¹⁵ graphs is MR95's *estimate*, not a count.
