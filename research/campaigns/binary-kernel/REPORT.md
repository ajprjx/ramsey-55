# Cycle 0022: binary adjacency kernels over 𝔽₂ (STOP)

Starting commit `cbddd1d`. The evaluation was run before the brief's full
six-phase campaign, which was not executed because its Phase 5 falsifier
already answers the central question.

## 1. Identities (Proved; generic, valid for every graph)

Let A be the 𝔽₂ adjacency matrix of a graph on n vertices.

- A is symmetric with zero diagonal, hence alternating, so rank A is even.
  For odd n (n = 43): ker A ≠ 0 and dim ker A is odd.
- Over 𝔽₂, Ā = J − I − A = A + I + J. It is also alternating, so ker Ā ≠ 0
  with odd dimension.
- For x ∈ ker A and y ∈ ker Ā:
  0 = xᵀĀy = xᵀAy + xᵀy + xᵀJy = 0 + xᵀy + (𝟏ᵀx)(𝟏ᵀy).
  So |S ∩ T| ≡ |S||T| (mod 2), where S and T are the supports.
- ker A ∩ ker Ā ⊆ ker(I + J) = {0, 𝟏}, since x = Jx = (𝟏ᵀx)𝟏. The vector 𝟏
  lies in both kernels exactly when every degree is even. This is the
  handshake parity of cycle 0020 again.

## 2. Ramsey-specific consequence (Proved, weak)

**Twin lemma.** In a (5,5,n)-graph with n ≥ 41 and all degrees ≤ 24
(H1), no kernel vector has support of size 2.

*Proof.* Support {u, v} means N(u) = N(v), so u ≁ v. Their common
non-neighbourhood has n − 2 − d vertices and no independent 3-set (with u
and v it would be an I5). It is K5-free, so it has at most 13 vertices.
Hence d ≥ n − 15 ≥ 26 > 24. ∎

Support size 1 means an isolated vertex, which is impossible. So every
kernel support has size at least 3. Arguments of this kind use the
codegree bounds and reach small supports only.

## 3. Data (`f2probe.py` → `f2probe_results.json`; exact, with self-checks)

The self-checks assert that every basis vector satisfies Ax = 0 and that
rank + nullity = n.

| set | kernel dimension | kernel support sizes |
|---|---|---|
| 656 known (5,5,42)-graphs | 0: 289 · 2: 331 · 4: 35 · 6: 1 | |
| 3,444 (5,5,41)-graphs (all deletions of every 8th known graph) | 1: 2,590 · 3: 827 · 5: 27 | minimum 10–30 (mode 14); all sizes 10–30 plus 32 occur |

No known 42-vertex graph has all degrees even.

## 4. Verdict: STOP

- Real odd-order Ramsey graphs (n = 41) already carry kernel supports of
  every size from 10 to 30. A restriction at n = 43 would have to use
  something true at 43 but false at 41. Only the degree and codegree
  numerics differ, and those have been shown repeatedly to be too smooth
  in n (0003–0021).
- The provable bound (size ≥ 3) is far below the observed sizes (≥ 10). A
  contradiction would have to exclude every support size up to 43, which is
  the original problem.
- The coupling identity holds for every graph.

**Classification.**
- Proved: §1 (generic) and the twin lemma.
- Empirical: §3.
- Not achieved: any Ramsey-specific obstruction.
