# AetherOrchestrate — Test Design

**Phase:** 3 of 7
**Status:** ✅ In progress
**Version:** draft
**Date:** 2026-11-10
**Depends on:** Phase 2 (INVARIANTS.md)
**Purpose:** Design the test suite for the 10 invariants and 5 operations.

---

## §1 Important

The number **107** from the v0.1.0 paper is a **hypothesis**, not a commitment.

The actual number of tests in this document is determined by the invariants (Phase 2) and the operations (Phase 1). It may be more or fewer than 107.

**Current count:** 24 tests (design phase)
**Reason:** Each invariant yields 1–4 tests; each operation yields 2–4 tests. The number will be finalized after Phase 4 (Simulator Implementation).

---

## §2 Test Categories

| Category | Count | Purpose |
|---|---|---|
| Invariant tests | 10 | One per invariant (I1–I10) |
| Operation tests | 5 | One per operation (Op1–Op5) |
| Integration tests | 4 | End-to-end flows |
| Edge-case tests | 5 | Failure modes and boundaries |
| **Total** | **24** | |

---

## §3 Invariant Tests

### T-I1 — Task uniqueness

**Invariant:** I1
**Given:** A goal with a decomposition that introduces tasks
**When:** The decomposition is admitted
**Then:** No task id appears twice for that goal
**Expected:** `len(set(tasks)) == len(tasks)`

### T-I2 — Decomposition acyclicity

**Invariant:** I2
**Given:** A decomposition with a potential cycle
**When:** The decomposition is admitted
**Then:** The `<` relation is acyclic
**Expected:** Topological sort succeeds

### T-I3 — Weak exclusivity

**Invariant:** I3
**Given:** Multiple claims on the same task
**When:** The system reaches a stable state
**Then:** At most one claim is active per task at each node
**Expected:** `count(active_claims_per_task) <= 1`

### T-I3' — Strong exclusivity

**Invariant:** I3'
**Given:** A strong-exclusive task with multiple claimants
**When:** The committee attests
**Then:** At most one claim is effective
**Expected:** `count(effective_claims) == 1`

### T-I4 — Schedule dependency-respect

**Invariant:** I4
**Given:** A DAG with `finish-to-start` edges
**When:** A schedule hint is computed
**Then:** Every `finish-to-start` predecessor appears before its successor
**Expected:** `index(a) < index(b)` for all FS edges

### T-I5 — Completion requires readiness

**Invariant:** I5
**Given:** A task with incomplete predecessors
**When:** A completion record is submitted
**Then:** The completion is rejected
**Expected:** `status != COMPLETED` if any predecessor is not `COMPLETED`

### T-I6 — Materialization determinism

**Invariant:** I6
**Given:** Two nodes with the same `S`
**When:** Both compute `G*(S)`
**Then:** `G*(S)` is identical on both nodes
**Expected:** `G*(S_X) == G*(S_Y)`

### T-I7 — Canonical convergence

**Invariant:** I7
**Given:** Two nodes that have received all decomposition deltas
**When:** Both compute `can(g; S)`
**Then:** The canonical decomposition is the same
**Expected:** `can(g; S_X) == can(g; S_Y)`

### T-I8 — Claim determinism

**Invariant:** I8
**Given:** Two nodes with the same `S`
**When:** Both compute `Assign(t; S)`
**Then:** The preferred assignee is the same
**Expected:** `Assign(t; S_X) == Assign(t; S_Y)`

### T-I9 — Window positivity

**Invariant:** I9
**Given:** Any fault scenario
**When:** The coordination window is computed
**Then:** `Δt_window > 0`
**Expected:** `t_form + t_prop + t_queue + t_verify > 0`

### T-I10 — Monotone admitted state

**Invariant:** I10
**Given:** Any state transition `S → S'`
**When:** The transition occurs
**Then:** `S ⊆ S'`
**Expected:** No delta is removed

---

## §4 Operation Tests

### T-Op1 — Decompose produces a valid decomposition

**Operation:** Op1
**Given:** A valid goal and a valid generator
**When:** `decompose(goal, ...)` is called
**Then:** A decomposition delta is produced with a well-formed `(T, <, κ, Acc)`
**Expected:** `T` is finite, `<` is acyclic, `κ` is total

### T-Op1' — Decompose rejects ill-formed decompositions

**Operation:** Op1
**Given:** A generator that produces a cyclic `<`
**When:** `decompose(goal, ...)` is called
**Then:** The decomposition is rejected
**Expected:** No delta is admitted

### T-Op2 — Assign produces a claim

**Operation:** Op2
**Given:** A task with at least one eligible agent
**When:** `assign(task, ...)` is called
**Then:** A claim delta is produced with a valid `lease_until`
**Expected:** `claim.task_id == task.id` and `claim.lease_until > now`

### T-Op2' — Assign rejects ineligible agents

**Operation:** Op2
**Given:** A task with no eligible agent
**When:** `assign(task, ...)` is called
**Then:** No claim is produced
**Expected:** `result == None` or `result.eligible == False`

### T-Op3 — Schedule respects dependencies

**Operation:** Op3
**Given:** A DAG with `finish-to-start` edges
**When:** `schedule(...)` is called
**Then:** The resulting schedule respects `G*(S)`
**Expected:** `feasible == True` and dependency order is respected

### T-Op4 — Track materializes acyclic graph

**Operation:** Op4
**Given:** A raw graph with a cycle
**When:** `track(...)` is called
**Then:** The materialized graph is acyclic
**Expected:** `G*(S)` is acyclic

### T-Op5 — Route delivers to assignee

**Operation:** Op5
**Given:** A task with an assigned agent
**When:** `route(...)` is called
**Then:** A delivery receipt is produced
**Expected:** `receipt.task_id == task.id` and `receipt.delivered == True`

---

## §5 Integration Tests

### T-Int1 — End-to-end: goal → task → claim → completion

**Flow:** Goal → Decompose → Assign → Claim → Completion
**Expected:** All 7 entities are created; invariants I1, I5, I10 hold

### T-Int2 — End-to-end: goal → task → schedule → route

**Flow:** Goal → Decompose → Schedule → Route
**Expected:** All 7 entities are created; invariants I4, I6, I9 hold

### T-Int3 — Re-assignment after lease expiry

**Flow:** Claim → (lease expires) → Takeover → Completion
**Expected:** Two claims; one active, one expired; invariants I3, I9 hold

### T-Int4 — Convergence after partition

**Flow:** Node A and Node B partition → both add deltas → heal
**Expected:** `S_A == S_B` after healing; invariants I6, I7, I8, I10 hold

---

## §6 Edge-Case Tests

### T-Edge1 — Empty goal

**Given:** A goal with no tasks
**When:** `decompose(goal)` is called
**Then:** A trivial decomposition (one task) is produced
**Expected:** `len(tasks) == 1` and `complete == False`

### T-Edge2 — Cycle in decomposition

**Given:** A generator that produces a cyclic `<`
**When:** `decompose(goal)` is called
**Then:** The decomposition is rejected
**Expected:** `ValueError` or `rejected == True`

### T-Edge3 — Concurrent conflicting edges

**Given:** Two nodes add `a → b` and `b → a` concurrently
**When:** Both are delivered
**Then:** `G*(S)` disregards one edge deterministically
**Expected:** `G*(S)` is acyclic; the disregarded edge is recorded

### T-Edge4 — Late edge after dependent task started

**Given:** A task started before its dependency edge arrived
**When:** The edge arrives
**Then:** The violation is flagged
**Expected:** `violation == True` (I5 not violated for the *completion*, but the *start* was out of order)

### T-Edge5 — Byzantine agent lies about completion

**Given:** A Byzantine agent submits a completion with a fake result hash
**When:** The completion is verified
**Then:** Verification fails
**Expected:** `verified == False` (this is a Phase 4 verification question, not an invariant)

---

## §7 Test-to-Invariant Mapping

| Test | Invariant | Operation |
|---|---|---|
| T-I1 | I1 | Op1 |
| T-I2 | I2 | Op1 |
| T-I3 | I3 | Op2 |
| T-I3' | I3' | Op2 |
| T-I4 | I4 | Op3 |
| T-I5 | I5 | Op2 |
| T-I6 | I6 | Op4 |
| T-I7 | I7 | Op1 |
| T-I8 | I8 | Op2 |
| T-I9 | I9 | (any) |
| T-I10 | I10 | (any) |
| T-Op1 | I2 | Op1 |
| T-Op1' | I2 | Op1 |
| T-Op2 | I3, I8 | Op2 |
| T-Op2' | I8 | Op2 |
| T-Op3 | I4 | Op3 |
| T-Op4 | I6 | Op4 |
| T-Op5 | — | Op5 |
| T-Int1 | I1, I5, I10 | (all) |
| T-Int2 | I4, I6, I9 | (all) |
| T-Int3 | I3, I9 | Op2 |
| T-Int4 | I6, I7, I8, I10 | (all) |
| T-Edge1 | — | Op1 |
| T-Edge2 | I2 | Op1 |
| T-Edge3 | I2, I6 | Op4 |
| T-Edge4 | I5 | Op4 |
| T-Edge5 | — | Op4 |

**Coverage:** All 10 invariants are tested; all 5 operations are tested.

---

## §8 Open Items

| Test | Open question |
|---|---|
| T-I3' | Which tasks are strong-exclusive? (Q3, Phase 1) |
| T-I5 | What if a completion arrives before its dependencies? (Q5, Phase 1) |
| T-I9 | What is the exact form of `t_form + t_prop + t_queue + t_verify`? (Q4, Phase 1) |
| T-Edge5 | How is completion verified? (Phase 4) |

These will be resolved in Phase 4 (Simulator Implementation).

---

## §9 Deliverables of Phase 3

| Deliverable | Status |
|---|---|
| Tests designed | ✅ 24 |
| Invariants covered | ✅ 10/10 |
| Operations covered | ✅ 5/5 |
| Edge cases | ✅ 5 |
| Integration tests | ✅ 4 |
| Test-to-invariant mapping | ✅ complete |

**Note:** The number 24 is the *design* count. It may change in Phase 4 (Simulator Implementation) if new edge cases are discovered.

**Next phase:** Phase 4 — Simulator Implementation.
