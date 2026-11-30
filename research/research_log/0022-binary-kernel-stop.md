# Research log 0022: 𝔽₂ adjacency kernels (STOP)

**Starting commit:** `cbddd1d`. Write-up:
`research/campaigns/binary-kernel/REPORT.md`.

- The identities are verified and all generic:
  - odd n gives a nonzero kernel of odd dimension, for A and for Ā;
  - |S ∩ T| ≡ |S||T| (mod 2);
  - ker A ∩ ker Ā ⊆ {0, 𝟏}.
- Ramsey-specific: kernel supports have size at least 3 (twin lemma).
- Falsifier: 3,444 real (5,5,41)-graphs have kernel dimension 1–5 and
  supports of every size 10–30 (plus 32). The idea cannot separate 43 from
  41.
- **STOP.** The full six-phase brief was not run; its own falsifier
  answers it.
