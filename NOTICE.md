NOTICE — third-party portions, attribution, and upstream licenses
===================================================================

This repository's own portions (this proof file, this README, this NOTICE)
are licensed under the Copy-Free/Stays-Free (CFSF) License — see LICENSE.
Nothing here changes the upstream licenses of third-party material; those
apply to their portions as published upstream.

- **The graph witness** — Geoffrey Exoo's 1989 Ramsey graph on 42 vertices
  (G. Exoo, "A lower bound for r(5,5)," J. Graph Theory 13(1):97-98, 1989),
  as published by Exoo on his own Ramsey constructions page
  (https://isu.indstate.edu/ge/RAMSEY/g55.42), redistributed here via
  daniel-munro/leaps-in-bounds (MIT as published),
  certificates/ramsey/ramsey-5-5-lower-43.g6, copied verbatim.
- **`LeapsInBounds/Statements/Ramsey.lean`** — the trusted statement of
  `Ramsey.LowerBound`/`Ramsey.UpperBound`, copied verbatim, unmodified, from
  daniel-munro/leaps-in-bounds (toolchain v4.35.0, Mathlib rev
  `56a005855ea17e0b0958f73ec801ae140b0a1679`). Do not modify this file
  without checking what it's shared with — changing it changes what this
  certificate means.
- **The proof technique conventions** (BadQuad / vertex-transitivity
  framework, `verify_witness.py`'s decoder, the CI workflow shape) follow
  BigO-Hunter/ramsey-5-5-lean-certificate, a sibling certificate for the
  weaker bound `R(5,5) >= 42` on a circulant 41-vertex graph, also CFSF
  licensed. This repository's own proof (`Ramsey55_43.lean`) does **not**
  reuse that file's vertex-transitivity lemmas, since Exoo's actual 42-vertex
  graph is not circulant (degrees 19-22, not vertex-transitive) — it proves
  clique-freeness directly over all 5-subsets instead. See the proof file's
  docstring for the technical reason and tradeoff.
- **This formalization** (`LeapsInBounds/Proofs/Ramsey55_43.lean`,
  `verify_witness.py`'s adaptation to the 43 witness, this README/NOTICE) —
  Claude (Fable 5), November 2026, working with ajprjx.
