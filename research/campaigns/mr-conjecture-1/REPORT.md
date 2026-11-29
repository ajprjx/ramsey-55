**Correction (cycle 14, `research_log/0014-theorem22-m4-cycle1.md`):**
the Phase-4 byproduct identity below (`Σ_v[...] = 0`) is **wrong** — it
assumed non-neighborhoods are `K4`-free, which is false (they are only
independent-4-set-free; checked directly against `Basic.lean`'s
`cliqueFree_nonNeighborhood`). The corrected form is
`Σ_v k4(nonN(v)) = Σ_v[...]` (an inequality in effect, not `=0`), and
cycle 14 derives a genuinely new bound using it. The rest of this
report (Phases 1-3, the independence argument) is unaffected — only the
Phase 4/5 "byproduct identity" claim needs this correction.

# Investigation: McKay–Radziszowski Conjecture 1 (1997)

Narrowly scoped, per task. No LP, no motif-catalogue expansion, no SAT,
no new enumeration beyond the diagnostics explicitly requested; spectral
and H1-formalization avenues not reopened.

## Phase 1 — Exact statement (from the primary source directly)

Fetched and read `pdftotext` output of the actual paper (not a
secondary summary; cross-checked independently against Engström 2010's
restatement, §3 below — the two match verbatim).

**Notation (McKay–Radziszowski, Section 2):** `s(J,G)` = number of
*induced* subgraphs of `G` isomorphic to `J`. For `v∈V(G)`:
`G_v^+ = G[N(v)]` (induced on the **neighborhood** of `v`) and
`G_v^- = G[V(G)∖N(v)∖{v}]` (induced on the **non-neighborhood**,
excluding `v` itself) — exactly the objects this repo already calls
`G.induce (G.neighborSet v)` and `G.induce (Gᶜ.neighborSet v)`.
`T_{m,j}`: `T_{m,0} = K_m ⊔ K_1`; `T_{m,j+1}` adds one edge from the
extra vertex to the `K_m` part; `T_{m,m}=K_{m+1}`. So `T_{3,1}` is the
*paw* (triangle + pendant), `T_{3,2}` is the *diamond* (`K_4` minus an
edge).

**Conjecture 1, verbatim:** for every graph `G` with `n` vertices,
`Σ_{v∈V(G)} (p1(G_v^+) + p2(G_v^-) + p3(G_v^+,G_v^-)) = 0`, where

```
p1(X) = n(n-3)s(K1,X) - (n²+2n-6)s(K1,X)² + 3n·s(K1,X)³ - 2s(K1,X)⁴
        + 2(n²+n-8)s(K2,X) - 12s(K2,X)²
        - 12(n-1)s(K1,X)s(K2,X) + 12s(K1,X)²s(K2,X)
        + 72s(C4,X) + 12(n-2)s(K3,X) + 24s(K_{1,3},X)
        + 24s(P4,X) + 24s(T_{3,1},X)
        + 12(n+2)s(P3,X) - 24s(K1,X)s(P3,X) + 32s(T_{3,2},X)

p2(Y) = 4s(K2,Y)² - 12s(K_{1,3},Y) - 8s(C4,Y) - 8s(T_{3,1},Y)
        - 24s(T_{3,2},Y) + 2(n-8)s(P3,Y)

p3(X,Y) = 4s(K1,X)s(P3,Y) - 2(n-2)s(K1,X)s(K2,Y) + 4s(K1,X)²s(K2,Y)
```

(`s(K1,X)=|X|`, `s(K2,X)=` edge count, `s(K3,X)=` triangle count, all
standard.) **Which parts concern which neighborhood:** `p1` is purely
about `G_v^+` (the neighborhood); `p2` is purely about `G_v^-` (the
non-neighborhood); `p3` is the genuine cross term coupling both. The
authors' own framing (end of Section 2) is explicit about why this
matters: they first prove (Lemma 2.3) that **every** identity of
"separable" form `p(G_v^+,G_v^-) = p1(G_v^+) + p2(G_v^-)` of degree
`≤6` is a linear combination of their proven `Theorem 2.2` family — so
Conjecture 1's genuine `p3` cross term places it **outside** that
classified family by construction, which is exactly why it was only a
conjecture, supported by "many thousands" of random-graph checks, not
a proof.

**Lean/symbolic-ready notation:** `s(J,X)` for the nine fixed small
`J` used here is exactly nine `Finset.card` computations over induced
subgraphs already expressible with this repo's existing machinery
(`G.induce`, `Finset.filter`/`SimpleGraph.cliqueFinset`-style counting)
— no new definitions needed beyond encoding each of
`K1,K2,K3,C4,K_{1,3},P4,P3,T_{3,1},T_{3,2}` as a fixed small
`SimpleGraph (Fin k)` and counting induced copies. Not attempted here
(see Phase 5 — not warranted given the leverage finding).

## Phase 2 — Mathematical verification: PROVEN, not merely observed

**Conjecture 1 has already been proven: Alexander Engström, "A proof of
the McKay–Radziszowski subgraph counting conjecture," arXiv:1002.4304
(2010).** Fetched and read directly (`pdftotext`), not from memory or a
summary. Engström's **Theorem 2.18** is a general machine: for any
graphs `J_1,...,J_k` and `J_1',...,J_l'`, `Σ_v Π_i s(J_i,G_v^-)·
Π_j s(J_j',G_v^+)` equals an explicit polynomial `Σ_{J} m_J(n)·j(J,G)`
in **global** (not per-vertex) inclusion–exclusion subgraph counts
`j(J,G)` of a fixed finite set of graphs `J` on at most
`1+Σ|V(J_i)|+Σ|V(J_j')|` vertices. His proof strategy for Conjecture 1
itself: expand every term of `p1+p2+p3`, summed over `v`, via this
machine into a polynomial in `n` and the global invariants
`g_2,...,g_{34}` (listing 33 fixed graphs on `≤5` vertices, Figure 1 +
his table), and show the resulting polynomial is **identically zero**.
He determined the exact coefficient polynomials `m_J(n)` by evaluating
on enough graphs to pin down a polynomial of known degree bound (a
rigorous interpolation, not a statistical fit), and verified the final
cancellation **both by hand and independently by computer algebra**
(exact symbolic arithmetic, not sampling or probability).

**Independent re-derivation attempted, per instruction, in two ways:**
1. Transcribed and tested the identity's *content* (not Engström's full
   machine) exhaustively and randomly — see Phase 3. All checks exact,
   zero violations, including an exhaustive check over **all 1252
   non-isomorphic graphs on `≤7` vertices** (not a sample: the identity
   is isomorphism-invariant, so this literally establishes it for
   every graph of order `≤7`).
2. As a calibration of method (not of Conjecture 1 itself), independently
   re-derived **Theorem 2.2** (already proven in the 1997 paper, not
   conjectural) specialized to `m=4` from the paper's own Lemma 2.1 +
   Lemma 2.2 (both transcribed directly, proofs included in the paper),
   obtaining:
   ```
   Σ_v s(K4,G_v^-) = Σ_v [ (n/4 - d(v) + 2)·s(K3,G_v^+)
                           + (1/2)·s(T_{3,1},G_v^+)
                           + (4/3)·s(T_{3,2},G_v^+)
                           + 3·s(K4,G_v^+) ]
   ```
   This matches the paper's own closed-form general-`m` statement
   term-by-term after substituting `m=4` (confirms both the
   transcription of the general formula and this derivation). Verified
   exactly against all 1252 atlas graphs — zero mismatches
   (`check_theorem22_m4` in the verification run, not kept as a
   separate file since it was a one-off calibration, not part of the
   campaign's deliverable).

**Equality holds for every finite simple graph, no additional
hypotheses** — confirmed both by citation (Engström's complete proof)
and by exact computation (Phase 3). No counterexample exists; Phase 2's
"if false, find the smallest counterexample" branch does not apply.

## Phase 3 — Computational diagnostics (exact, not a substitute for the proof)

`research/campaigns/mr-conjecture-1/check_conjecture1.py` — all nine
induced-subgraph counts computed from scratch via exact combinatorial
enumeration (a single combined pass over `k`-subsets per vertex-set,
classified by `(edge count, degree sequence)`, not networkx's own
clique/isomorphism routines — independent of how networkx is used
elsewhere only for graph *representation* and the atlas/complement
utilities).

| Check | Graphs | Violations |
|---|---|---:|
| Exhaustive, all non-isomorphic graphs on `≤7` vertices (`networkx.graph_atlas_g`) | 1252 | **0** |
| Random `G(n,p)`, `n∈{10,15,20,30}`, `p∈{0.1,0.3,0.5,0.7,0.9}`, 3 trials each | 60 | **0** |
| Real McKay 42-vertex catalogue (328 graphs) + their 328 complements (a genuinely distinct check — `p1≠p2` structurally, so `G` and `Ḝ` give different instances, not a redundant repeat) | 656 | **0** |

Total: 1968 graphs checked exactly, zero violations. **This is a
diagnostic corroborating Engström's proof, not a replacement for it**
— per the task's explicit instruction, no claim here rests on this
computation alone.

## Phase 4 — Relevance to `R(5,5)=43`

**Unconditional facts used** (no H1, no C1, no catalogue-derived
assumption): both `G_v^+=N(v)` and `G_v^- =` non-`N(v)` of a
hypothetical `(5,5,n)`-free graph are themselves `(4,5)`-free — in
particular **`K4`-free** — by `cliqueFree_neighborhood`/
`cliqueFree_nonNeighborhood` (`Basic.lean`, already unconditional,
proved cycle 1).

**Which terms vanish:** inspecting `p1,p2,p3` term-by-term, **none of
Conjecture 1's own terms vanish** from `K4`-freeness — it has no
`s(K4,·)` term anywhere (its highest-degree 4-vertex motifs are `C4`,
`K_{1,3}`, `P4`, `T_{3,1}`, `T_{3,2}` — none of which `K4`-freeness
forbids: a diamond, `K_{1,3}`, a `C4`, etc. all exist comfortably
inside `K4`-free graphs). This is a genuine, checked finding, not an
assumption.

**By contrast, Theorem 2.2's `m=4` identity (§Phase 2) *does* collapse**
under exactly this fact: `s(K4,G_v^+)=0` and `s(K4,G_v^-)=0` for every
`v`, unconditionally, since both induced subgraphs are `K4`-free. Both
sides' `K4` terms vanish, leaving a clean, **exact, unconditional**
identity for any hypothetical `(5,5,n)`-free graph:
```
Σ_v [ (n/4 - d(v) + 2)·s(K3,G_v^+) + (1/2)·s(T_{3,1},G_v^+) + (4/3)·s(T_{3,2},G_v^+) ] = 0
```
— a genuine byproduct of this investigation, from an *already-proven*
theorem (not Conjecture 1), **not previously used in this program**
(cycle 11's K4/triangle work used `Σ_v T(G[N(v)]) = 4·K4(G)`, a
different, weaker relation with no use of Theorem 2.2's family at all).

**Independence from Theorem 2.2's `m=4` identity:** genuinely
independent, for a reason stronger than "looks different" — the
authors' own **Lemma 2.3** proves that *every* degree-`≤6` identity of
the separable form `p1(G_v^+)+p2(G_v^-)` is a linear combination of
Theorem 2.2's family. Conjecture 1 is **not separable** (it has a real
`p3` cross term) and contains genuine products/squares
(`s(K1,X)²`, `s(K2,Y)²`, `s(K1,X)s(P3,Y)`, etc.) that no instance of
Theorem 2.2 (linear in each individual motif count) can produce. So
Conjecture 1 cannot be a restatement of, or implied by, any linear
combination of Theorem-2.2-family identities — confirmed from the
primary source's own classification result, not by inspection alone.

**Does combining them create a new, usable constraint?** Only
partially, and not to a numerical contradiction. The two identities
*do* share motifs (`s(K3,G_v^+)`, `s(T_{3,1},G_v^+)`, `s(T_{3,2},G_v^+)`
appear in both), so one could use the Theorem-2.2 byproduct identity
above to eliminate one of these three sums from Conjecture 1's `p1`
term before using `p1+p2+p3=0`. But this only *re-expresses* the
relation — it does not bound anything numerically, because **every
other term in `p1,p2,p3`** (`s(C4,·)`, `s(K_{1,3},·)`, `s(P4,·)`,
`s(P3,·)`, `s(K2,·)` and all their products, in both `G_v^+` and
`G_v^-`) remains a quantity with **no known extremal bound** for
`(4,5,d)`-graphs in the literature — a strictly larger version of
cycle 11's finding (which identified the same kind of gap for just
triangle counts; here it's six further, less-studied motif families at
once). Deriving such bounds from scratch for all of them is
substantially beyond this cycle's narrow scope and the task's explicit
hard stops (no new LP, no motif-catalogue expansion).

**Specific structural case eliminated:** none. No case was ruled out.

## Phase 5 — Decision

1. **Exact statement of Conjecture 1:** given in full in Phase 1, from
   the primary source directly.
2. **Proof/counterexample/obstruction:** **Proven** — Engström (2010),
   arXiv:1002.4304, a complete algebraic proof (Theorem 2.18 machine +
   exact polynomial cancellation, verified by hand and independently by
   computer algebra). No counterexample exists. Independently
   corroborated here by exact computation (Phase 3).
3. **Computational diagnostics:** 1968 graphs checked exactly (1252
   exhaustive on `≤7` vertices, 60 random up to `n=30`, 656 from the
   real catalogue and its complements) — zero violations.
4. **Specialized identity for a hypothetical 43-vertex graph:**
   Conjecture 1 itself does **not** simplify (no vanishing terms under
   `(5,5)`-freeness). A **different, already-proven** identity
   (Theorem 2.2, `m=4`) *does* collapse cleanly under the same
   unconditional `K4`-freeness fact — given in Phase 4 — and is the
   one concrete new output of this cycle.
5. **Independent mathematical information:** yes, Conjecture 1 is
   algebraically independent of Theorem 2.2's family (Lemma 2.3-backed
   argument, Phase 4) — but independence of the *identity* does not
   imply independence of *usable leverage*: specializing it adds no
   vanishing structure, unlike Theorem 2.2's `m=4` case.
6. **Strongest concrete consequence obtained:** the unconditional,
   exact identity `Σ_v [(n/4-d(v)+2)s(K3,G_v^+) + (1/2)s(T_{3,1},G_v^+)
   + (4/3)s(T_{3,2},G_v^+)] = 0` for any hypothetical `(5,5,n)`-free
   graph, derived from Theorem 2.2 (already proven) plus this
   program's own cycle-1 neighborhood lemma — **not from Conjecture 1**.
7. **Recommendation: close the Conjecture-1-specific direction.** It is
   true, independently interesting, and now independently re-verified
   here, but specializing it to the Ramsey setting does not produce
   the kind of automatic simplification that would make it tractable
   within this program's current toolkit — pursuing it further would
   require new extremal bounds on six under-studied motif families,
   a materially larger version of cycle 11's already-identified gap,
   and exactly the kind of scope expansion the task's hard stops
   warn against. **Flag, but do not pursue now:** the Theorem-2.2
   `m=4` byproduct identity above is a clean, unconditional, previously
   unused relation and a legitimate candidate for a future, separately
   gated cycle — it was not developed further here, consistent with
   this task's narrow scope.

**Success criterion assessment:** not met for Conjecture 1 itself (true,
but no new independently-useful constraint survives specialization);
partially met as an unplanned byproduct (the Theorem 2.2 `m=4`
specialization), reported plainly as a flagged candidate, not
oversold as the task's intended result.
