# AetherOrchestrate — Invariant Definition

**Phase:** 2 of 7
**Status:** ✅ In progress
**Version:** draft
**Date:** 2026-11-10
**Depends on:** Phase 1 (SPECIFICATION.md)
**Purpose:** Identify the properties that AetherOrchestrate must never violate.

---

## §1 What Is an Invariant?

An invariant is a property that must hold in every reachable state of the system. If an invariant is violated, the system is incorrect — regardless of how "well" it performs.

Invariants are derived from the specification (Phase 1), not from the paper's assumptions.

---

## §2 Invariants

### I1 — Task uniqueness

**Statement:** No task id appears twice in the set of tasks for a goal.

**Formal:**
```

∀ g ∈ Goals, ∀ S ∈ AdmittedStates:

|{t : t.goal_id = g.id}| = |{t.id : t.goal_id = g.id}|

```

**Derived from:** E2 (Task), E3 (Decomposition)
**Violation:** Duplicate tasks make assignment non-deterministic and scheduling infeasible.
**Check:** Scan `S` for task ids, group by `goal_id`, verify no duplicates.

---

### I2 — Decomposition acyclicity

**Statement:** The `<` relation in any admitted decomposition is acyclic.

**Formal:**
```

∀ d ∈ Decompositions(S):
¬∃ t₁, t₂, ..., tₙ ∈ d.T : t₁ < t₂ < ... < tₙ < t₁

```

**Derived from:** E3 (Decomposition, "Constraint: `<` must be acyclic")
**Violation:** A cyclic decomposition has no valid schedule.
**Check:** Topological sort of `<` succeeds without cycle detection.

---

### I3 — Assignment exclusivity (weak)

**Statement:** At most one claim is active per task at any time, under weak exclusivity.

**Formal:**
```

∀ t ∈ Tasks(S), ∀ X ∈ HonestNodes:
|{c : c.task_id = t.id ∧ c.active(X)}| ≤ 1

```

**Note:** Under weak exclusivity, multiple claims may be *issued* but only one is *active* at a given node. Under strong exclusivity (see I3'), at most one claim is *effective*.

**Derived from:** E5 (Claim), Op2 (Assign)
**Violation:** Concurrent active claims on the same task produce conflicting execution.
**Check:** For each task, count active claims per node.

### I3' — Assignment exclusivity (strong)

**Statement:** At most one claim is effective per task requiring strong exclusivity.

**Formal:**
```

∀ t ∈ StrongExclusiveTasks(S):
|{c : c.task_id = t.id ∧ c.effective}| ≤ 1

```

**Note:** This invariant holds only for tasks in the strong-exclusive class. The class is determined by Q3 (Phase 1, §4).

**Derived from:** Op2, §4 Q3
**Violation:** Duplicate execution of non-idempotent, non-compensable tasks.
**Check:** For each strong-exclusive task, verify at most one effective claim.

---

### I4 — Schedule dependency-respect

**Statement:** For any two tasks `a`, `b` with a `finish-to-start` edge `a → b`, `a` appears before `b` in any schedule hint.

**Formal:**
```

∀ s ∈ ScheduleHints(S), ∀ (a, b, FS) ∈ Edges(S):
index_s(a) < index_s(b)

```

**Derived from:** E4 (Dependency Edge), Op3 (Schedule)
**Violation:** Scheduling a task before its dependencies is incorrect.
**Check:** For each schedule hint, iterate edges and verify order.

---

### I5 — Completion requires readiness

**Statement:** A task can only be marked `COMPLETED` if all its `finish-to-start` predecessors are also `COMPLETED`.

**Formal:**
```

∀ t ∈ Tasks(S) : t.status = COMPLETED ⟹
∀ (p, t, FS) ∈ Edges(S) : p.status = COMPLETED

```

**Derived from:** E6 (Completion), Op4 (Track)
**Violation:** Completing a task out of order is a correctness bug.
**Check:** For each completed task, recursively verify all predecessors are completed.

---

### I6 — Materialization is acyclic and deterministic

**Statement:** The materialized graph `G*(S)` is acyclic and is a deterministic function of `S`.

**Formal:**
```

∀ S, S' ∈ AdmittedStates:
S = S' ⟹ G(S) = G(S')
∀ S ∈ AdmittedStates:
G*(S) is acyclic

```

**Derived from:** E4, Op4, §4 Q6
**Violation:** Two nodes with the same `S` must compute the same `G*(S)`. Non-determinism breaks convergence.
**Check:** Apply materialization twice to the same `S` and verify equality; run topological sort on `G*(S)`.

---

### I7 — Canonical decomposition convergence

**Statement:** Once all decomposition deltas are delivered, every honest node selects the same canonical decomposition.

**Formal:**
```

∀ g ∈ Goals, ∀ X, Y ∈ HonestNodes:
Delivered(X) = Delivered(Y) ⟹ can(g; S_X) = can(g; S_Y)

```

**Derived from:** Op1, §4 Q1 (P1)
**Violation:** If two honest nodes select different canonical decompositions, work diverges.
**Check:** Simulate delivery of all deltas; compare `can(g; S)` across nodes.

---

### I8 — Claim determinism

**Statement:** The preferred assignee is a deterministic function of `S`.

**Formal:**
```

∀ t ∈ Tasks, ∀ X, Y ∈ HonestNodes:
S_X = S_Y ⟹ Assign(t; S_X) = Assign(t; S_Y)

```

**Derived from:** Op2, §4 Q2
**Violation:** Non-determinism makes eligibility ambiguous.
**Check:** Compute `Assign` twice on the same `S`; verify equality.

---

### I9 — Coordination window positivity

**Statement:** The coordination window at any honest node is strictly positive.

**Formal:**
```

∀ X ∈ HonestNodes, ∀ φ ∈ Faults:
Δt_window(X, φ) > 0

```

**Derived from:** §4 Q4 (P2)
**Violation:** If the window were zero, the node would act on information it does not yet have.
**Check:** Verify that `t_form + t_prop + t_queue + t_verify > 0` for all fault scenarios.

---

### I10 — Monotonicity of admitted state

**Statement:** The admitted state `S` grows only by delta insertion. No delta is removed.

**Formal:**
```

∀ S, S' ∈ AdmittedStates, S → S':
S ⊆ S'

```

**Derived from:** E4 ("Edges are append-only"), Op4 ("G(S) only grows")
**Violation:** Removing deltas breaks convergence.
**Check:** For each state transition, verify `S ⊆ S'`.

---

## §3 What the Invariants Do NOT Require

The invariants do **not** require:

- **CRDT:** Invariants I6, I7, I8, I10 are about determinism and convergence, not about the data structure used. A CRDT is one way to satisfy them; it is not the only way.
- **Gossip:** Invariants are about states, not about how states are reached.
- **BFT:** No invariant mentions Byzantine behaviour. BFT is a threat model (Phase 3, Q6), not an invariant.
- **AetherMesh:** No invariant references AetherMesh specifically.
- **107 tests:** Invariants do not determine the number of tests.

---

## §4 Invariant Dependency Graph

Some invariants depend on others:

```

I10 (monotone S)
├── I6 (deterministic G*)
├── I7 (canonical convergence)
└── I8 (claim determinism)

I2 (decomposition acyclic)
├── I4 (schedule dependency-respect)
└── I5 (completion readiness)

I3/I3' (exclusivity)
└── I9 (coordination window positivity)

```

**Reading:** I6, I7, I8 depend on I10. If `S` is not monotone, none of them can be guaranteed.

---

## §5 Open Items

The following invariants are **proposed** but not yet established:

| Invariant | Open question |
|---|---|
| I3' (strong exclusivity) | Which tasks require strong exclusivity? (Q3, Phase 1) |
| I5 (completion readiness) | What if a completion arrives before its dependencies? (Q5, Phase 1) |
| I9 (window positivity) | What is the exact form of `t_form + t_prop + t_queue + t_verify`? (Q4, Phase 1) |

These will be resolved in Phase 3 (Test Design).

---

## §6 Deliverables of Phase 2

| Deliverable | Status |
|---|---|
| Invariants defined | ✅ 10 (I1–I10) |
| Formal statements | ✅ |
| Derived from | ✅ Phase 1 entities/operations |
| What invariants do NOT require | ✅ explicit |
| Dependency graph | ✅ |

**Next phase:** Phase 3 — Test Design.
