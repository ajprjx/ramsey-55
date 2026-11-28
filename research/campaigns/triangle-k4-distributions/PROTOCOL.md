# Campaign protocol: triangle/K4 distributions

**Scope:** restrict to new structural restrictions from triangle/K4 counts
in neighborhoods, non-neighborhoods, and their overlaps (not spectral —
that family is closed, see `research/PROOF_STATE.md` history 0005-0010).

**State, in one place, so tasks don't repeat the full research history:**
see `HYPOTHESES.md` (verdicts) and `REPORT.md` (final summary) in this
directory. Do not re-read all of `research/research_log/` per task — the
one-paragraph summaries in `PROOF_STATE.md`'s History section are enough
context for continuing this campaign.

**Harness:** `research/harness/` — `g6.py` (decoder + exact graph
primitives), `run_campaign.py` (CLI, one command, writes JSON + prints a
compact summary — see `research/harness/README.md`).

**Catalogue:** `research/data/r55_42some.g6`, 328 graphs, sha256
`067902e853d87b49bcef0d1d4c0e3bbadd238ee18bc65341b079a3ca4780eccb`. See
`CATALOGUE_PROVENANCE.md` for the 328-vs-656 reconciliation.

**Stop conditions in force:** a direct counterexample to `(5,5)`-freeness
in the catalogue; a claim duplicating cycle 4's or Angeltveit-McKay's work;
an unjustifiable assumption; no path from claim to contradiction; two
independent derivations failing without a new mechanism.
