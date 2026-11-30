# Open obligations

Things that are stated, used, or implied somewhere and not yet discharged.
Distinct from `HYPOTHESES.md` (externally-sourced facts we chose to assume)
— this is for internal gaps in the program's own argument.

1. **`R(4,5) ≤ 25` has no Lean proof.** See `HYPOTHESES.md` H1. Not
   attempted. Likely the single highest-value next formalization target if
   this program continues past bare degree bounds.
2. **No structural restriction beyond `18 ≤ d(v) ≤ 24` exists yet.** The
   task brief's §3.A asks about triangle/K4 counts, common-neighborhood
   intersections, counting identities, and an exact LP relaxation of the
   "global excess identity." None of this has been started.
3. **No pointed-graph / gluing formalization.** §3.B of the task brief.
   Not started; would need the Angeltveit–McKay papers read in detail first
   (not yet done beyond citing their existence and bound history).
4. **No computational engine.** §3.C (`engine/graph`, `engine/lp`,
   `engine/sat`, `engine/enumeration`, `certificates/`). Not built. Per
   `PROOF_STATE.md`, these directories are intentionally not created as
   empty placeholders.
5. **No completeness argument for any enumeration.** Flagged explicitly
   since the task brief is emphatic about this: a SAT-UNSAT result or an
   LP-feasibility result is not a theorem without one, and none exists yet
   because no enumeration has been attempted.

## Status update (2026-11-29, appended; entries above are left as written)

Items 2–5 above predate cycles 0011–0021 and are out of date:
- **2 (structural restrictions, counting, LP):** attempted. Triangle/K4
  counts (0011, `triangle-k4-distributions/`), MR counting identities
  (0013–0015), and the excess-identity range check (0003) were all closed
  without a contradiction. Edge-rooted structure (0016), rooted SDP (0017),
  neighbourhood overlap (0018) and parity (0020) were also closed.
- **3 (gluing):** attempted. Pairwise gluing is nearly unconstrained
  (0018: 2,080/2,080 SAT).
- **4 (computational engine):** a SAT/DRAT workflow now exists
  (`catalogue-reconstruction/`, `parity-degree/`, `extreme-degree/`).
- **5 (completeness of enumerations):** every UNSAT claim made so far
  (0019) has a drat-trim-verified certificate and an explicit completeness
  argument. No claim rests on an uncertified enumeration.
- **1 (R(4,5) ≤ 25 in Lean):** **still open**, and still load-bearing.
