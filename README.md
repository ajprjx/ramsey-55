# ramsey-55

Machine-checked proof of **`R(5,5) ≥ 43`** in Lean 4 + Mathlib, from Geoffrey
Exoo's actual 1989 witness graph — the real published lower bound, not the
weaker `R(5,5) ≥ 42` toy certificate that exists elsewhere for a circulant
41-vertex graph.

**Theorem.** `LeapsInBounds.Proofs.Ramsey55_43.ramsey_5_5_lower_43 :
LeapsInBounds.Ramsey.LowerBound 5 5 43` — i.e. there exists a graph on 42
vertices with no 5-clique and no independent set of size 5.

```
'LeapsInBounds.Proofs.Ramsey55_43.ramsey_5_5_lower_43' depends on axioms:
[propext, Classical.choice, Quot.sound,
 dec_W_loopless._native.native_decide.ax_1_1,
 dec_W_symm._native.native_decide.ax_1_1,
 no_pentuple_W._native.native_decide.ax_1_1,
 no_pentuple_Wc._native.native_decide.ax_1_1]
```

No `sorry`. The standard three axioms, plus four `native_decide` axioms —
disclosed, not hidden; see "Why `native_decide`" below.

## Where this came from

This grew out of an audit of the Ramsey-R(5,5) page on isitsolved.com: the
real 42-vertex witness for `R(5,5) ≥ 43` had been deposited as raw graph6
data (`daniel-munro/leaps-in-bounds`, 2026-11-14, downloaded straight from
Exoo's own page), but nobody had machine-checked it in Lean — only a
*different*, weaker `R(5,5) ≥ 42` certificate existed, on a smaller,
circulant 41-vertex graph. This repository closes that specific gap.

## Why `native_decide`

Exoo's actual graph is **not circulant**: its degree sequence is
`{19, 20, 21, 22}`, not constant, so it isn't vertex-transitive. The existing
`R(5,5) ≥ 42` certificate's trick — shift any hypothetical 5-clique so it
touches vertex `0`, cutting the search from all 5-subsets down to quadruples
of `0`'s neighbors (`20⁴ = 160,000` cases) — doesn't apply here, because
there's no group of adjacency-preserving shifts to use for the reduction.

So this proof instead checks **all** `42⁵ ≈ 1.3×10⁸` raw 5-tuples directly
(twice — once for 5-cliques, once for independent 5-sets, via the complement
graph). That's well within reach for compiled, `native_decide`-checked code
(the whole proof builds in well under 5 minutes), but almost certainly too
slow for pure kernel `decide` to finish in reasonable time — we tried, and
even the much smaller 42×42 symmetry/irreflexivity side-checks alone ran for
8+ minutes of kernel reduction without finishing, so we didn't risk the big
checks that way. `native_decide` adds one extra trusted-compiler axiom per
call beyond the standard three (propext, Classical.choice, Quot.sound) —
a real but well-understood and widely-used tradeoff, visible in full above
rather than glossed over.

A pure-kernel version is possible in principle (e.g. a smarter combinatorial
reduction specific to this graph's actual structure, rather than brute 5-tuple
enumeration) but we haven't found one; it's open work, see below.

## Proof method

1. `W : SimpleGraph (Fin 42)` from an explicit 42×42 adjacency table,
   decoded directly from `ramsey-5-5-lower-43.g6`.
2. `cliqueFree5_of_no_pentuple`: a generic lemma — if no five pairwise-distinct
   vertices are pairwise adjacent, the graph is `CliqueFree 5`. Standard
   clique-to-tuple extraction via `Finset.equivFinOfCardEq`, no
   vertex-transitivity needed (contrast with the 41-vertex file's
   `cliqueFree_of_no_badQuad`, which does need it).
3. `no_pentuple_W` / `no_pentuple_Wc`: the two `42⁵`-case checks, one for `W`
   and one for `Wᶜ` (independent sets), each `native_decide`.
4. `ramsey_5_5_lower_43 := ⟨W, W_cliqueFree, Wc_cliqueFree⟩`.

## Research program: toward `R(5,5) ≤ 43` (branch `research/upper-43`)

This branch also hosts an open research effort to establish the matching
upper bound, which would determine `R(5,5)` exactly. **Status: not close.**
The published upper bound (46, Angeltveit–McKay 2024/2025) took the field
decades to get this far; closing it to 43 entirely is a larger ask than any
single step in that history, and it isn't even established that `R(5,5)=43`
is true. See `research/PROOF_STATE.md` for the honest current state,
`research/HYPOTHESES.md` for a load-bearing gap this whole research
direction depends on (`R(4,5) ≤ 25` has no Lean proof anywhere), and
`research/research_log/` for cycle-by-cycle notes. `LeapsInBounds/Proofs/
Upper43/Basic.lean` has the one thing actually proved so far: the standard
`18 ≤ d(v) ≤ 24` degree bound for a hypothetical (5,5,43)-graph — proved
unconditionally at the structural level, conditional on the `R(4,5) ≤ 25`
gap at the numeric level, with that dependency an explicit function
argument rather than a hidden axiom.

## Build (the R(5,5) ≥ 43 certificate above)

```bash
elan toolchain install leanprover/lean4:v4.35.0   # or let elan resolve lean-toolchain
lake exe cache get   # fetch Mathlib olean cache (several GB)
lake build            # a few minutes, dominated by the two native_decide checks
```

## Independent witness check (outside Lean)

`verify_witness.py` decodes `ramsey-5-5-lower-43.g6` with a self-contained
exact graph6 decoder (no networkx) and exhaustively verifies no 5-clique /
no independent 5-set:

```bash
python3 verify_witness.py ramsey-5-5-lower-43.g6
# n=42 edges=428 degrees=[19, 20, 21, 22]
# VERDICT: R(5,5) >= 43 certified (graph on 42 vertices, clique-free 5 and indep-free 5)
```

## Files

- `LeapsInBounds/Statements/Ramsey.lean` — trusted statement of `LowerBound`
  / `UpperBound` (copied verbatim from daniel-munro/leaps-in-bounds; don't
  modify — see NOTICE.md)
- `LeapsInBounds/Proofs/Ramsey55_43.lean` — the certificate proof
- `ramsey-5-5-lower-43.g6` / `.yml` — the graph witness and its provenance
  metadata (copied verbatim from daniel-munro/leaps-in-bounds, itself from
  Exoo's own page)
- `verify_witness.py` — the independent Python decoder/checker

## What's still open here

- `R(5,5)` itself is still open: the best known bounds are `43 ≤ R(5,5) ≤ 46`
  (upper bound: Angeltveit & McKay, arXiv:2409.15709). This repository only
  machine-checks the lower-bound side of a fact already established on paper
  since 1989 — it doesn't move the frontier.
- A pure-kernel (`decide`-only, no `native_decide`) version of this specific
  proof, exploiting whatever partial structure Exoo's graph does have (it's
  not circulant, but it may have *some* smaller symmetry group worth finding)
  to cut the `42⁵` search down the way the 41-vertex certificate's full
  circulant symmetry does.

## License

Licensed under the CFSF License — see [LICENSE](LICENSE); originally from
[github.com/darkhipo/cfsf](https://github.com/darkhipo/cfsf). The witness
graph and the trusted statement file are redistributed from
daniel-munro/leaps-in-bounds (MIT as published) — see [NOTICE.md](NOTICE.md)
for full attribution.
