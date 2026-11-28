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
