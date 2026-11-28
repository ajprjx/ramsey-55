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
