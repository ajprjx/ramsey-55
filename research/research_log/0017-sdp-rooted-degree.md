# Research log 0017 — rooted flag-algebra SDP for the degree (closed at gate)

**Starting commit:** `53d4dc3`. Full write-up:
`research/campaigns/sdp-rooted/REPORT.md`.

- Got the Lidický–Pfender code (`lidicky.name/pub/ramsey/anc.zip`), built
  CSDP from source, and ported their Sage rounding to exact Python.
- **Reproduced a published bound with a rational PSD certificate:** for
  R(K3,K6) at order 8, δ ≥ 0.05698792 (exact rational), so R(3,6) ≤ 18.
  This matches their table entry ⌊18.54⌋.
- The root-blob model gives a trivial bound (deg ≤ 41) at orders 6 and 7,
  certified. Cause: the root has measure 1/42, so its neighbourhood
  constraints are diluted.
- The neighbourhood-coloured model gives d(v) ≤ 35.06 at order 6
  (7,320 graphs), exact certificate. Order 7 (98,560 graphs, ≈78 GB) is
  infeasible here.
- Calibration: the R(4,5) relaxation gives ≤ 31 at order 6 and ≤ 29 at
  order 7 (paper: ≤ 28 at order 9). The method can't even recover d ≤ 24.
- Soundness: real rooted blow-ups of all 656 catalogue graphs were never
  missing from the generated family (≈42k samples). The complement
  symmetry checks pass.
- **Gate failed. Direction closed.** The missing ingredient is R(4,5)-level
  global information about neighbourhoods, which bounded-order local
  densities don't capture.
