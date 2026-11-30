# Rejected approaches

Nothing has been tried and rejected yet at the mathematical level — this
research program is one cycle old. One implementation approach was tried
and reversed within R55-001 itself, logged here for the record since it's
exactly the kind of mistake worth not repeating:

## Transporting `CliqueFree` via `SimpleGraph.map` + `Equiv`

While proving `card_lt_of_cliqueFree`, the first attempt built an
isomorphic copy of the induced subgraph on `Fin m` via
`(H.induce t).map e.toEmbedding` for `e : {x // x ∈ t} ≃ Fin m`, intending
to then invoke the `Ramsey.UpperBound` hypothesis on that copy. This
requires `(G.map f)ᶜ = Gᶜ.map f` for bijective `f`, which has no direct
Mathlib lemma and needs proving via the existential form of `map_adj`
(messy — surjectivity witnesses on both sides of an `↔`).

**Replaced with:** `comap` along a plain injective embedding
`f : Fin m ↪ β` (from `Function.Embedding.nonempty_of_card_le`) instead of
`map` along a bijective one. `CliqueFree` pulls back cleanly along *any*
injective function (clique-freeness is a universally-quantified absence
statement, so restricting the domain can only help), and
`(H.comap f)ᶜ = Hᶜ.comap f` for injective `f` is a two-line `ext`/`simp`
proof, no surjectivity needed. Lesson: when transporting `CliqueFree`
facts, prefer `comap` along an embedding over `map` along an equiv unless
the target type genuinely needs enumerating — `comap` only ever needs
injectivity, never surjectivity, and complementation commutes with it for
free.

## Closed research directions (cycles 0003–0022; appended 2026-11-29)

Each line gives the direction, its log, and the measured reason it closed.
- Excess-identity range relaxation: 0003. Per-vertex ranges are 50–60
  wide and contain 0, so the slack absorbs any single vertex.
- Common-neighbourhood triangle counting: 0004. Fails by a large margin
  across all degrees.
- Spectral moments and eigenvalue bounds: 0005–0010. Margin about 15–20×;
  structural, not a loose bound.
- Triangle count vs K4 ≤ T: 0011. The needed triangle lower bounds
  for (4,5,18..22)-graphs don't exist.
- MR counting identities, paw/diamond bound: 0013–0015. Exactly tight on
  real 42-vertex data.
- Edge-rooted four-region decomposition: 0016. The only joint information
  is the gluing problem itself.
- Rooted flag-algebra SDP: 0017. Gives d ≤ 35 at order 6; order 7 needs
  about 78 GB; the relaxation lacks R(4,5)-level information.
- Neighbourhood overlap and pairwise gluing: 0018. Gluing is nearly
  unconstrained; the rigidity is global.
- Reconstruction from the 656-graph catalogue: 0019. Completeness of the
  catalogue is itself open, and a 43-vertex graph shares no 41-vertex
  subgraph with any known graph.
- Degree parity: 0020. Prior art; it only selects the degree-22/24 cases.
- Degree-24 rooted SAT: 0021. 0/13 neighbourhoods decided in 900 s, with
  no gain from the proved strengthening.
- F₂ adjacency kernels: 0022. The identities are generic, and real
  41-vertex Ramsey graphs have kernel supports of size 10–32.
- Edge-tail LP at n = 43, and interleaved pruning: 0023 adversarial check.
  The LP duplicates the 0003 relaxation; pruning is refuted by 0018.
