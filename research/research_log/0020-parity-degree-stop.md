# Research log 0020: degree parity at n = 43 (STOP)

**Starting commit:** `b097e5e`. Full write-up:
`research/campaigns/parity-degree/REPORT.md`.

- **Candidate (Theorem P, Proved given H1).** A (5,5,43)-graph G has a
  vertex of degree 22 or 24 in G or in its complement. The proof combines
  the handshake lemma (43 is odd), the window [18,24], and the fact that
  d ↦ 42 − d preserves parity.
- **Complete chain.** R(5,5) ≤ 43 ⟺ L24 ∧ L22, where Ld says no
  (5,5,43)-graph has a vertex of degree d. Given C1, L22 alone suffices.
- **Prior art.** MR95 used parity to exclude the all-degree-11 case.
  Gauthier–Brown 2024 (arXiv:2404.01761, Lemmas 5–7) generalised it to "an
  even-degree splitting vertex exists". The transfer to (5,5,43) is routine
  and is not a new technique.
- **Tests.**
  - Exact rooted SAT encoding, validated on known graphs: 12/12 true
    assignments accepted and 360/360 flips classified correctly.
  - L24 pilot: Kissat did not decide any degree-24 instance within
    300–900 s. Lower-bound cost is more than 10 CPU-years over the 352,366
    R(4,5,24) neighbourhoods.
  - L22 needs R(4,5,22), which has never been catalogued (≈10¹⁵ graphs).
- **Verdict: STOP.** Parity is a genuine global 43-vs-42 constraint. But it
  only selects which local case to glue, and the surviving case d = 22 is
  the infeasible middle of the window.

**Correction (2026-11-29):** "more than 10 CPU-years" for L24 holds only
for the naive encoding used here, not for every method. L24's real cost is
unknown. The STOP rests on L22. See REPORT §8.
