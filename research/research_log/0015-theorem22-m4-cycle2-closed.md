# Research log 0015 — m=4 Theorem 2.2 exploitation, cycle 2/3: closed

**Clarification (cycle 16 audit):** in the witness below, `19=a_T+b_T+c_T`
is the budget constraint `d−3`, and `11` is the *weighted* value
`(1/2)b_T+(2/3)c_T`. Re-verified independently; the certificate is
correct. See `research/campaigns/edge-rooted/REPORT.md` Phase 0.

**Starting commit:** `ed5a24b`. Scope per cycle 1's own recommendation,
narrowed to exactly one question, no wider reopening.

## The one question

Cycle 1 (`research_log/0014`) derived the unconditional per-triangle bound
`(1/2)b_T + (2/3)c_T <= d/2` (where, for a triangle `T={a,b,c}` in `N(v)`,
`b_T`/`c_T` count externals of `N(v)` adjacent to exactly 1/exactly 2 of
`T`), via the trivial `0/1/2` split plus the triple-common-neighborhood
bound `c_T<=9`. Combined with the `[18,24]` conditional degree range, this
falls short of a contradiction by exactly `0.75` per triangle at `d=24`.
Cycle 1's recommendation: run one more cycle, scoped to exactly "does a
sharper proof exist for this bound, closing ~15% of the gap at
`d in {22,23,24}`? If a short, focused attempt does not find it, close
this direction entirely."

## Attempted tightenings (by hand)

1. **Mutual independence within each pair-group** (`S_ab`, the externals
   adjacent to exactly `{a,b}`, is independent — already implicit in the
   `<=3`-per-pair derivation via `N(v)∩N(a)∩N(b)` being an independent set
   of size `<=4` including `c`). Checked whether the three pair-groups
   combine into a single larger independent set (which would force
   `c_T<9`): they don't — `S_ab`, `S_ac`, `S_bc` are pairwise disjoint by
   construction but adjacency *between* groups is unconstrained, so no
   merge is forced. No improvement.
2. **Triangle-freeness of `b_T^x`** (the externals adjacent to exactly one
   fixed vertex `x` of `T`, not the other two): genuinely new fact — any
   triangle inside `b_T^a` together with `{v,a}` would be a `K5`, forbidden.
   Combined with `alpha(N(v))<=4` (via `b_T^a` plus the *other* two
   triangle vertices... concretely plus one of `b,c`, which are both
   non-adjacent to all of `b_T^a`), `alpha(b_T^a)<=3`. Triangle-free +
   independence-number-`<=3` gives, by `R(3,4)=9`, `|b_T^a|<=8` (and
   likewise for `b_T^b`, `b_T^c`). This is real and new, but **does not
   bind**: `8+8+8=24 > d-3` for every `d<=24` already, so it's weaker than
   the trivial aggregate bound `b_T<=d-3` and never improves the LP.

Neither hand-derived route produced a sharper bound. Per the task's
instruction to use computation for falsification rather than as a
substitute for derivation, checked whether the existing bound is actually
loose on real data before searching further.

## Computational falsification: the bound is exactly tight on real data

`cycle2/per_triangle.py` computes `(a_T,b_T,c_T)` for every real triangle
inside every `N(v)` in the 42-vertex catalogue, exactly (integer
arithmetic — no need for `Fraction` beyond the LP-value comparison), and
compares `(1/2)b_T+(2/3)c_T` against `d/2`.

**Result: the per-triangle bound is attained with exact equality by real
triangles, at every one of the four observed degrees (`d=19,20,21,22`) —
including `d=22`, the lowest degree in the target range.** Concrete
witness: catalogue graph index `0`, vertex `39` (`d=22`), triangle
`{9,30,40}` inside `N(39)`: `a_T=0, b_T=10, c_T=9`, giving
`(1/2)(10)+(2/3)(9) = 5+6 = 11 = d/2` exactly — the unique LP-optimal
integer point (`c_T` maxed at `9`, remaining budget `d-12=10` all going to
`b_T`, `a_T=0`), realized exactly, not approximated.

This is a genuine falsification, not an absence-of-evidence result: **no
inequality strictly sharper than `(1/2)b_T+(2/3)c_T<=d/2`, applied
uniformly to every triangle, can be true**, because this specific real
triangle in a real `(5,5,42)`-free graph meets it with equality. Any
"sharper proof" sought by this cycle's question would have to be false as
a general statement. This is a stronger, more decisive outcome than "we
looked and didn't find one" — it is "one provably does not exist along
this route."

(Caveat, stated plainly: this witness is at `n=42`, not `n=43` — the
narrow target is `d in {23,24}` at `n=43`, which cannot be checked
directly, no such graph existing or the problem would be settled. But the
question this cycle was scoped to answer was about the *bound itself*,
which is a statement about `(d,b_T,c_T)` alone, not about `n` — and the
bound is tight at `d=22` regardless of `n`. There is no reason internal to
the derivation to expect the `d=23,24` cases to behave differently; the
bound's structure doesn't reference `n` at all.)

## Decision: close this direction entirely

Per cycle 1's own stated exit condition, met exactly: a short, focused
attempt did not find a sharper bound, and in fact positively ruled one
out along this route. **Closing the m=4 Theorem 2.2 specialization
direction.** No cycle 3 is warranted — the agent-loop policy's "stop early
when the direction is a no-go" applies; running a third cycle here would
be re-litigating a closed inequality with no new mechanism in hand, which
the policy explicitly forbids ("do not repeat failed inequalities with
different constants").

See `research/campaigns/theorem22-m4-specialization/REPORT.md` (cycle 2
section appended) for the full write-up.
