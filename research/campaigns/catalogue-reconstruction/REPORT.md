# 43-vertex reconstruction from the R(5,5) 42-vertex catalogue

Starting commit `16ec654`. Tools: nauty 2.9.3 (`labelg`, `countg`),
CaDiCaL 1.5.3 and Glucose 4 via python-sat, drat-trim (built from
`github.com/marijnheule/drat-trim`).

## 1. Phase 0: the central premise is false, so the campaign is reframed

The brief treats `r55_42some.g6` as "the complete classification" of
(5,5,42)-graphs. **It is not.**

- McKay's data page says: *"McKay and Radziszowski expanded this to 656
  graphs and conjectured that there are none larger. However, there could
  be more with 42 vertices and even some with 43–47 vertices."*
- McKay–Radziszowski, JCTB 69 (1997), §4: *"We further conjecture, though
  this time with Geoff's dissent, that the number of (5,5,42)-graphs is
  precisely 656."*

**Consequence (Proved, given §2).** None of the 656 known graphs extends,
so "the catalogue is complete" ⇒ R(5,5)=43 immediately: a (5,5,43)-graph
G would have G−v known, so G would be an extension of a known graph.
Assuming the classification therefore assumes the conclusion. No
deletion-consistency argument can remove that assumption, because every
deletion of a hypothetical 43-vertex graph is necessarily an *unknown*
graph (§2). The campaign was reframed to certify what the known catalogue
does imply.

**Catalogue validation (exact).**
- `r55_42some.g6`: 328 graph6 lines, SHA-256 `067902e8…80eccb` (matches
  `CATALOGUE_PROVENANCE.md`); every graph has n=42.
- Complements are **not** in the file. Adding them gives 656 graphs.
- All 656 are (5,5)-free (exact check, `g6.is_r55_free`) and have 656
  distinct nauty canonical forms, so there are no self-complementary or
  duplicate entries.
- Automorphism groups (`countg --a`): 212 graphs have \|Aut\|=1 and 116
  have \|Aut\|=2. Symmetry reduction therefore buys at most a factor of 2.

**Data model.** One unlabeled representative per isomorphism class
(`H{i}` from the file, `H{i}c` for its complement), loaded as adjacency
sets on vertices 0..41. Isomorphism is tested only by equality of nauty
canonical graph6 strings. Labeled realizations are never assumed: every
derived object (deletion, extension) is canonicalized before comparison,
and the explicit vertex labels and adjacency sets are kept alongside.

## 2. Phase 1: one-vertex extensions (`extend.py`)

H+x with N(x)=S is (5,5)-free **iff** H[S] contains no K4 and H[V∖S]
contains no independent 4-set (H itself is (5,5)-free). That gives a CNF
over 42 variables, with one clause per K4 and one per independent 4-set
(2,297–2,331 clauses per graph). This is an exact encoding: all 2⁴² sets
are covered, with no symmetry pruning needed.

| | result |
|---|---|
| graphs with an admissible extension | **0 / 656** |
| UNSAT, certified by drat-trim from CaDiCaL DRAT proofs | **656 / 656** |
| Glucose 4 agrees | 656 / 656 |

**Theorem 1 (Proved, computer-certified).** None of the 656 known
(5,5,42)-graphs has a (5,5)-free one-vertex extension. Hence for every
(5,5,43)-graph G and every vertex v, G−v is not isomorphic to any known
graph. This **reproduces** McKay–Radziszowski 1997 ("we checked that none
of these 656 graphs can be extended"); it is not new. What's new here is
that it is independently re-derived with checkable certificates:
`phase1_drat_proofs.tar.gz` plus `phase1_cnf_sha256.txt`, and the CNFs
regenerate deterministically from `extend.py`.

**Phases 2–4 (extension deletions, pairwise and higher-order consistency
of extensions) are vacuous.** There are no extensions to delete from, and
the first necessary condition already eliminates everything.

## 3. Replacing Phases 2–3: deletion closure and pairwise compatibility of the known family

**Closure (`closure.py`, cross-checked by `closure_crosscheck.py`).** Take
all 27,552 one-vertex deletions H−v. Up to isomorphism these form **19,478**
distinct 41-vertex graphs. Every admissible re-extension of every one of
them was enumerated:

| | result |
|---|---|
| re-extensions found | 22,690 |
| re-extensions **not** in the known 656 | **0** |
| sanity check: true N(v) recovered | 19,478 / 19,478 |
| CaDiCaL vs Glucose solution sets identical | 19,478 / 19,478 |
| enumeration completeness (CNF + blocking clauses UNSAT) DRAT-verified | **19,478 / 19,478** |
| re-extensions per 41-vertex class (count of classes) | 1: 16,766 · 2: 2,430 · 3: 82 · 4: 184 · 5: 14 · 6: 2 |

**Theorem 2 (Proved, computer-certified; trust boundary: nauty canonical
forms).** If a (5,5,42)-graph has an induced 41-vertex subgraph isomorphic
to a one-vertex deletion of a known graph, it is itself known.

**Corollary (Proved, from Theorems 1–2).** A (5,5,43)-graph G shares **no**
41-vertex induced subgraph with any known (5,5,42)-graph. *Proof:* if
G−{u,v} ≅ H−w with H known, then G−u is a (5,5,42)-graph containing that
41-vertex graph, so G−u is known by Theorem 2, which contradicts
Theorem 1. ∎

This too is implied by McKay–Radziszowski's stronger reported procedure
(delete three vertices in all ways, re-extend, repeat to closure). Here it
is certified only for one deletion level, but with checkable proofs.

**Pairwise compatibility of the known graphs (`pair_compat.py`, exact).**
Define H_i ~ H_j when H_i−u ≅ H_j−v for some u, v.
- 2,538 compatible pairs out of 214,840 (**density 0.0118**); each graph
  is compatible with between 2 and 13 others.
- Of the 19,478 classes, 16,772 come from a single known graph; 2,426 are
  shared by 2 graphs, 82 by 3, 182 by 4, 14 by 5, and 2 by 6.
- The relation is complement-closed. It has **exactly 4 connected
  components, of sizes 280, 280, 48 and 48.** H and its complement are
  never in the same component. One 48-component contains only file graphs
  and the other only complements. The 280-components are mirror images:
  278 file graphs plus 2 complements, and the reverse.

## 4. Feasibility verdict (Phase 5)

| Gate condition | Status |
|---|---|
| Extension enumeration tractable | yes, trivially (3 min for all 656, exact) |
| Deletion compatibility restrictive | yes, maximally: 0 extensions survive the *first* condition |
| Representation exact | yes (canonical forms + DRAT) |
| **Converts into an obstruction for an unknown 43-vertex graph** | **no** |

**Why the central question has a negative answer.** The obstruction "every
deletion must be in the catalogue, and the deletions must be mutually
consistent" only binds if the catalogue is complete. The certified facts
point the other way: any (5,5,43)-graph lies entirely outside the known
family. None of its 43 deletions is known, and none of its 903 41-vertex
induced subgraphs appears among the 19,478 deletion classes of known
graphs. The catalogue therefore gives no handle on such a graph. The only
statement that would close the gap is the completeness of the 656
graphs, which is the open McKay–Radziszowski conjecture. Proving it
requires excluding (5,5,42)-graphs that share no large induced subgraph
with known ones. That is a classification problem at order 42, explicitly
out of scope and far beyond the program's means (cf. the Angeltveit–McKay
cost estimates in `research_log/0002`).

## 5. Classification of results

- **Proved (computer-certified):** Theorem 1, Theorem 2 and the Corollary.
  These reproduce and independently certify McKay–Radziszowski 1997.
- **Conditional:** if the 656 known graphs are all the (5,5,42)-graphs,
  then R(5,5)=43 (immediate from Theorem 1).
- **Empirical (exact facts about the known set, no universal claim):** the
  4-component structure (280/280/48/48) under 41-vertex overlap; 86% of
  41-vertex deletions have a unique re-extension; Aut sizes are 1 or 2.
- **Strongest new observation (new to this program; not found in
  MR97 §4):** under "shares a 41-vertex induced subgraph", the known
  family is disconnected into two complementary pairs of clusters. So the
  known (5,5,42)-graphs are not one move-connected family at distance 1.
  This doesn't advance an upper bound.

## 6. Reproduce

```
python3 -m venv venv && venv/bin/pip install python-sat networkx; brew install nauty
# drat-trim: clone github.com/marijnheule/drat-trim, cc -O2 -o drat-trim drat-trim.c; set DRAT in extend.py
venv/bin/python extend.py --proofs PROOFDIR       # Phase 0 + Theorem 1 (~3 min)
venv/bin/python closure.py                        # Theorem 2 (~3 min)
venv/bin/python closure_crosscheck.py --drat 100000   # Glucose + DRAT completeness (~10 min)
venv/bin/python pair_compat.py                    # compatibility graph (~15 s)
```

## 7. Recommendation: stop

Reconstruction from the catalogue can't produce an unconditional
obstruction, because the catalogue's completeness is the open problem
itself. The program's remaining honest options are the ones identified
before: formal verification work, or a genuinely new idea for excluding
(5,5,42)-graphs that lie far from the known family.
