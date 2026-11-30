# Cycle 0023 Implementation Plan: housekeeping, cycle 0022, degree-24 cost measurement

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fix the documentation gaps, commit cycle 0022, record the
closures of A and idea 2, count the R(4,5,24) parents, and then (after
review) estimate the per-instance degree-24 gluing cost by sampling cubes.

**Architecture:**
- Scripts live under `research/campaigns/{binary-kernel,cube-estimate}/`.
- They reuse `extreme-degree/{rooted_sat,sb,encode}.py` for CNFs and nauty
  for canonical forms.
- Kissat and drat-trim solve and check.

**Tech Stack:** Python 3 (venv with python-sat), nauty 2.9.3
(`delptg`, `labelg`), Kissat 4.0.4, drat-trim, cc.

**Spec:** `research/campaigns/cube-estimate/DESIGN.md`

## Global Constraints
- Commits: `git -c user.name=ajprjx -c user.email=alistairnjoseph@gmail.com commit`; push to `origin research/upper-43`.
- `PROOF_STATE.md`, `OPEN_OBLIGATIONS.md` and `REJECTED_APPROACHES.md`: append only.
- Catalogue: `r45_24.g6`, 352,366 lines, SHA-256 prefix `83ca4028f206b2fa`.
- Count estimate cited as about 1.8 × 10¹⁵ for R(4,5,22) (AM24 Table 1), not 1.9 × 10¹⁵.
- Step 3: at most 24 h of machine time; cube limit 300 s; gates exactly as in DESIGN.md.

## Review Focus
- The catalogue file is missing or has the wrong hash: scripts must abort before computing.
- A cube is SAT: it must be decoded to a 43-vertex graph and checked against brute-force K5/I5 detection, never trusted as is.
- The trace enumerator is wrong on the admissibility predicate: cross-check against a Python brute force on random subsets (Task 4).
- Kissat ends on its time limit with no `s` line: record as UNKNOWN, never as UNSAT.
- A DRAT check fails: the cube is reported as unverified and not counted as UNSAT.

---

### Task 1: Append documentation corrections

**Files:** Modify (append only):
- `research/OPEN_OBLIGATIONS.md`
- `research/PROOF_STATE.md`
- `research/REJECTED_APPROACHES.md`
- `research/campaigns/nbhd-overlap/REPORT.md`

- [ ] **Step 1:** Append a dated "Status update (2026-11-29)" to `OPEN_OBLIGATIONS.md`. Obligations 2–5 have been attempted in cycles 0011–0021; give each a pointer and its outcome. Obligation 1 (H1) is still open.
- [ ] **Step 2:** Append a correction entry to the `PROOF_STATE.md` history. The "What is NOT established" section predates cycles 0011–0021, and SAT, enumeration and LP were all attempted there.
- [ ] **Step 3:** Append a "Closed directions (cycles 0003–0022)" list to `REJECTED_APPROACHES.md`. Give one line per direction, with its log number and the measured reason.
- [ ] **Step 4:** Append to the nbhd-overlap report that the AM24 Table 1 estimates are 1.8 × 10¹⁵ (22), 5.6 × 10¹⁷ (21) and 8.57 × 10¹⁸ (20).
- [ ] **Step 5:** Verify with `git diff --stat`: only additions (no `-` lines other than headers) in the four files.

### Task 2: Commit cycle 0022 (binary kernels)

**Files:**
- Create: `research/campaigns/binary-kernel/f2probe.py` (from the scratchpad), `f2probe_results.json`, `REPORT.md`
- Create: `research/research_log/0022-binary-kernel-stop.md`

- [ ] **Step 1:** Copy the script and make it write `f2probe_results.json` next to itself.
- [ ] **Step 2:** Run it. Expected values:
  - 42-vertex kernel dimensions {0: 289, 2: 331, 4: 35, 6: 1};
  - 41-vertex kernel dimensions {1: 2590, 3: 827, 5: 27};
  - minimum support 10.
- [ ] **Step 3:** Write the report:
  - the identities with their derivations;
  - the twin lemma (support ≥ 3), with its proof;
  - the statistics;
  - verdict STOP, because supports of size 10–32 already occur in real 41-vertex Ramsey graphs.
- [ ] **Step 4:** Commit Tasks 1–2 together and push.

### Task 3: Record the closures of A and idea 2 (step 1)

**Files:** Create: `research/campaigns/cube-estimate/REPORT.md` (sections 1–2), plus `DESIGN.md` and `PLAN.md` (already written).

- [ ] **Step 1:** Write REPORT §1, the adversarial outcome as in DESIGN.md, with the Table 1 tail counts:
  - e = 114: 133 graphs; e = 113: 30,976 graphs;
  - the 0003 slack numbers.
- [ ] **Step 2:** Commit.

### Task 4: Parent count (step 2)

**Files:** Create: `research/campaigns/cube-estimate/parents.sh`, `parents_result.txt`.

**Interfaces:** Produces `parents_result.txt`, with one line `distinct_23_vertex_parents=<int>`.

- [ ] **Step 1:** Check the catalogue hash prefix; abort on mismatch.
- [ ] **Step 2:** Run `delptg -d1 r45_24.g6 | labelg -q | sort -u | wc -l`. This lists all 24 one-vertex deletions per graph, canonicalises them and counts the distinct classes.
- [ ] **Step 3:** Cross-check on the first 1,000 graphs: the Python count (decode, delete, `labelg` via the existing `canon` helper) must equal the same pipeline restricted to `head -1000`.
- [ ] **Step 4:** Record the count, and the ratio 352,366 / parents as the ceiling on one-vertex grouping gain. Add REPORT §3. Commit and push.

**Stop here for human review before Task 5.**

### Task 5: Cube-sampling cost estimate (step 3)

**Files:** Create in `research/campaigns/cube-estimate/`:
- `traces.c`
- `cube_sample.py`
- `cube_results.jsonl`
- REPORT §4

**Interfaces:**
- `traces A.g6 > traces.txt`: one 24-bit mask per line. These are all T ⊆ A with |T| ≥ 7 such that A∖T contains no independent 4-set.
- `cube_sample.py CAT INDEX NSAMPLE LIMIT`: builds E0 + SB from `extreme-degree/encode.py` mode `E0`, adds unit clauses fixing vertex 24's trace, runs Kissat, and appends JSON (index, cube mask, result, CPU s).

- [ ] **Step 1:** Test the trace enumerator. Pick 10,000 random subsets of a fixed A; the Python predicate must agree with membership in the `traces` output for every one.
- [ ] **Step 2:** For instances 252846 (e=116), 326185 (e=132) and 252420 (e=123), record the cube counts.
- [ ] **Step 3:** Sample 50 cubes per instance (seed 0), with a 300 s limit and 8 in parallel.
- [ ] **Step 4:** For each UNSAT cube, rerun with a DRAT proof, check it with drat-trim, and record `verified`. For any SAT cube, decode the graph and brute-force check it.
- [ ] **Step 5:** Compute the estimate and apply the gates from DESIGN.md. Write REPORT §4, log 0023 and the PROOF_STATE entry. Commit and push.

### Task 6 (conditional on GO): second-level cubes and grouping

Only if Task 5 returns GO. It gets its own plan, written after Task 5's numbers.
