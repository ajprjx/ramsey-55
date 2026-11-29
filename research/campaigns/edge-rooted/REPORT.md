# Edge-rooted structural restrictions — cycle 1 (closed)

Starting commit `cbb7411`. Script: `check_edge_rooted.py` (exact, stdlib,
reuses `research/harness/g6.py`); output `results.json`.

## Phase 0 — audit of the cycle-2 certificate (`research_log/0015`)

**No error in the certificate. The brief's inconsistency came from mixing
up two different quantities.** Recomputed from scratch on graph `0`,
vertex `39`, triangle `{9,30,40}`:

- `d(39)=22`; `{9,30,40}⊂N(39)` and it is a triangle; no external vertex is
  adjacent to all three (`K4`-freeness holds).
- `a_T=0, b_T=10, c_T=9`. **`a_T+b_T+c_T = 19 = d−3`**: this is the budget
  constraint (every one of the `d−3` other vertices of `N(v)` falls into
  exactly one class), not the bound.
- **The bound is on the weighted sum `(1/2)b_T + (2/3)c_T = 5 + 6 = 11 =
  d/2`.** Equality holds.
- Where the weights come from (checked again here): `paws(N(v)) = Σ_T b_T`
  (a paw has exactly one triangle) and `2·diamonds(N(v)) = Σ_T c_T` (a
  diamond has two triangles). So `(1/2)p+(4/3)q = Σ_T[(1/2)b_T+(2/3)c_T]`.
  Recomputed independently on 20 vertices of graph 0: 0 mismatches.

`0015` and the cycle-2 section of the m=4 `REPORT.md` already give the
weighted form explicitly. My chat summary at the end of cycle 2
("giving 11 = d/2") left out the weights, which is probably where the
confusion started. A one-line clarification has been added to `0015`;
nothing else changes.

## Phase 1 — decomposition and exact restrictions

For an edge `uv`: `C=N(u)∩N(v)`, `A=N(u)∖N[v]`, `B=N(v)∖N[u]`,
`D=V∖(N[u]∪N[v])`.

**Sizes (exact):** `|A|=d(u)−1−|C|`, `|B|=d(v)−1−|C|`,
`|D|=n−d(u)−d(v)+|C|`. Note `N(u)=A∪C∪{v}`, `nonN(u)=B∪D`,
`N(v)=B∪C∪{u}`, `nonN(v)=A∪D`.

**Characterization lemma (proved; the main structural output).** `G` is
`(5,5)`-free **if and only if**
1. `G' = G−{u,v}` is `(5,5)`-free;
2. `A∪C` is `K4`-free;
3. `B∪C` is `K4`-free;
4. `C` is `K3`-free;
5. `α(B∪D) ≤ 3`;
6. `α(A∪D) ≤ 3`.

*Proof.* Take a 5-set `S`. If `u,v∉S`, it's covered by (1). If `u,v∈S`,
`S` can't be independent (`uv` is an edge), and it's a clique iff `S∖{u,v}`
is a triangle in `N(u)∩N(v)=C`, ruled out by (4). If `u∈S, v∉S`: `S` is a
clique iff `S∖{u}` is a `K4` in `N(u)∖{v}=A∪C` (2), and independent iff
`S∖{u}` is an independent 4-set in `nonN(u)=B∪D` (5). The case `v∈S, u∉S`
is symmetric, giving (3) and (6). Each condition is also necessary. ∎

Checked on all 656 catalogue graphs (328 plus complements) and all
282,408 edges: 0 violations of (2)–(6).

**Region restrictions that follow.** Every one of these is a fact about a
single neighborhood or non-neighborhood:

| Region | Restriction | Size bound | Catalogue max | Source |
|---|---|---|---:|---|
| `C` | `K3`-free, `α≤4` | `≤13` (`R(3,5)=14`) | **13 (tight)** | edge codegree, item 5 |
| `A` | `K4`-free, `α≤3` | `≤17` (`R(4,4)=18`) | 13 | `A` = non-neighborhood of `v` *inside* `G[N(u)]` |
| `B` | symmetric | `≤17` | 13 | same |
| `D` | `K5`-free, `α≤3` | `≤24` (`R(5,4)=25`) | 16 | `D⊂nonN(u)`, with `u` non-adjacent to all of it |

The bound on `A` looks joint, since it uses `u` and `v`, but it isn't:
`A` is the non-neighborhood of `v` inside the `(4,5)`-graph `G[N(u)]`, so
it is the existing `cliqueFree_nonNeighborhood` applied one level down.
Its corollary `|C| ≥ d(u)−18` is just the minimum-degree bound for
`(4,5,d)`-graphs.

**Cross-region adjacency.**
- `A–C`, `B–C`, `A–D`, `B–D`: each pair of regions lies inside one of
  `N(u)`, `nonN(u)`, `N(v)`, `nonN(v)`, so these adjacencies are governed
  by single-vertex facts.
- **`A–B` and `C–D`: these are the only pairs of regions not contained in
  any single neighborhood or non-neighborhood of `u` or `v`.** None of
  conditions (2)–(6) involves a set meeting both `A` and `B`, or both `C`
  and `D`. So, as a direct consequence of the lemma, **the adjacency on
  these pairs is constrained only by condition (1)**, the `(5,5)`-freeness
  of the 41-vertex graph `G'`. Neither `u` nor `v` adds any constraint
  there.

## Phase 2 — genuinely joint constraints

So by the lemma, a genuinely joint restriction is exactly a consequence of
(1) applied to 5-sets that mix `A` with `B` or `C` with `D`, given
(2)–(6). Candidates:

- **J1 (A–B independent sets).** If `I_A⊂A` and `I_B⊂B` are independent
  with no edges between them, then `|I_A|+|I_B|≤4`. *Proof:* their union
  is independent in `G`. Unconditional and genuinely joint, but it is a
  direct instance of the hypothesis. Consequence: `G[A]` is `K4`-free, so
  `|A|≥9 ⇒ α(A)≥3` (`R(4,3)=9`), and `|B|≥4 ⇒ α(B)≥2`. Then every
  independent 3-set of `A` has an edge to every non-edge of `B`, so
  `e(A,B)>0`. At `n=43`, `|A|=d(u)−1−|C|` has no unconditional lower
  bound, and under the conditional `[18,24]` with `|C|≤13` only `|A|≥4`,
  so even `e(A,B)>0` isn't forced in general. Catalogue: `e(A,B)≥10` always. No case
  eliminated.
- **J2 (C–D cliques).** For an edge `c₁c₂` in `C`, `N(c₁)∩N(c₂)∩D` is
  triangle-free. Already implied by item 4 (the common neighborhood of
  any edge is triangle-free). Not new.
- **J3 (C–D independent sets).** Same shape as J1, with `α(C)≤4` and
  `α(D)≤3`. It's an instance of the hypothesis; nothing forced.
- **Aggregating the cross edges (the natural counting route).** Proved
  and checked exactly:
  `Σ_{uv∈E} e(A_uv,B_uv) = 4·#(induced C4 in G)` (each induced `C4` is
  counted once from each of its 4 edges, with `ab` the opposite edge), and
  `Σ_{uv∈E} e(C_uv,D_uv) = #(induced paws in G)` (`uv` is the paw's
  triangle edge opposite its degree-3 vertex). Verified on graphs 0, 100
  and 327 (19112=19112, 18930=18930, and so on). **So summed over all
  edges, the only joint data are global 4-vertex induced-subgraph counts.**
  That is exactly the McKay–Radziszowski subgraph-counting framework,
  closed in cycles 13–15 and on this task's do-not-reopen list.

## Phase 3 — forced configuration

None obtained. The lemma turns "find a forced edge-rooted configuration
and refute it" into "show that no `(5,5,41)`-graph `G'` has a vertex
partition `(A,B,C,D)` satisfying (2)–(6) with the sizes above." **That is
exactly the Angeltveit–McKay gluing problem** (`research_log/0002`: pick
an edge, take both neighborhoods as `(4,5)`-graphs, then SAT-glue the
`A–B` and `C–D` edges). Their version of this computation took about 15
CPU-years for `R(5,5)≤46`, and they state that going further needs new
theory. The edge-rooted decomposition is not a new idea relative to the
literature. It is the frame of the current best upper-bound proof.

## Phase 4 — catalogue falsification

All 656 graphs, 282,408 edges, exact:
- Conditions (2)–(6): 0 violations.
- `|C|∈[6,13]` (the bound of 13 is attained). `|A|,|B|∈[6,13]`,
  `|D|∈[6,16]`.
- `A–B` cross density is between 0.261 and 0.595 (G and complements);
  `C–D` is between 0.298 and 0.625. The cross graphs are never empty and
  never complete. This is a catalogue regularity, not a theorem. No proof
  of a density bound was found: the only constraint on these edges is
  condition (1).
- Cross-edge sums equal induced `C4` and paw counts exactly (3 graphs).

## Phase 5 — feasibility gate

1. **Strongest new joint restriction:** the characterization lemma. It's
   exact, unconditional, and proved above. Its useful content is negative
   and sharp: the joint information sits entirely in the `A–B` and `C–D`
   adjacencies, and those are constrained only by `(5,5)`-freeness of
   `G−{u,v}`.
2. **Not implied by existing lemmas?** The lemma is new to this program,
   but it is the elementary bookkeeping behind Angeltveit–McKay's method.
   J1 and J3 are direct instances of the hypothesis. J2 is item 4.
3. **Configuration forced or eliminated:** none.
4. **Remaining gap:** any elimination needs a theorem about how
   `(5,5,41)`-graphs can be partitioned under (2)–(6). That is a global
   statement about 41-vertex graphs, the same difficulty as the original
   problem. The aggregate route collapses into closed subgraph-counting
   territory.
5. **Credible path to a contradiction at 43?** No, not by hand. The only
   known way to exploit this decomposition is exhaustive gluing, which
   the primary source says doesn't scale further without new theory.

## Recommendation

**Close this direction.** The success criterion (a case elimination) is
not met, and the policy's continuation conditions are not met either.
The lemma is a new unconditional theorem for this program, but it is a
reduction to a known-hard problem (gluing), not a reduction to explicit
finite cases that could be checked here. Running a follow-up cycle would
mean computing more edge-rooted statistics, which the policy rules out.
Lean formalization of the lemma would be cheap (case split on
`S∩{u,v}`) but wouldn't advance anything, so it hasn't been done.
