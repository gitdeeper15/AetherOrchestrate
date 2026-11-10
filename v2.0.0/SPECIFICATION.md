# AetherOrchestrate — Architectural Specification

**Phase:** 1 of 7
**Status:** ✅ In progress
**Version:** draft (from v0.1.0 paper)
**Date:** 2026-11-10
**Source paper:** DOI 10.5281/zenodo.24095399
**Purpose:** Convert the v0.1.0 hypothesis into an operational specification that can be tested.

---

## §1 Scope

This document specifies the architectural surface of AetherOrchestrate as described in the v0.1.0 paper. It is deliberately narrow: it states what AetherOrchestrate must be able to express, and leaves the mechanism open.

AetherOrchestrate answers the question:

> **What should agents do next, and how is work decomposed, assigned, scheduled, ordered, and routed without a central coordinator?**

The specification does **not** commit to CRDT, gossip, BFT, AetherMesh, or any specific number of tests. These are decisions for later phases, based on what the specification and invariants require.

---

## §2 Entities

Seven entities are required. Each is defined at the level needed to express the five operations.

### E1 — Goal

A high-level objective that can be decomposed into tasks.

| Field | Type | Description |
|---|---|---|
| `id` | content-addressed | Unique identifier |
| `description` | string | Natural-language description |
| `authority` | Principal | Who declared the goal |
| `created_at` | timestamp | When the goal was declared |
| `acceptance` | predicate | What counts as goal completion |

**Constraint:** A goal's `id` is immutable. Its `description` may be extended (with metadata) but not replaced.

### E2 — Task

A unit of work that can be assigned to an agent.

| Field | Type | Description |
|---|---|---|
| `id` | content-addressed | Unique identifier |
| `goal_id` | reference | The parent goal |
| `requires` | set[Capability] | Capabilities needed to execute |
| `acceptance` | predicate | What counts as task completion |
| `duration` | optional number | Estimated duration (for scheduling) |

**Constraint:** A task's `id` is immutable.

### E3 — Decomposition

A tuple `(T, <, κ, Acc)` where:

- `T` is a finite set of task ids
- `<` is a strict partial order on `T` (irreflexive, transitive)
- `κ : T → 2^Cap` assigns required capabilities
- `Acc` is an acceptance predicate over completed tasks

**Constraint:** `<` must be acyclic. If it is not, the decomposition is ill-formed and must be rejected.

### E4 — Dependency Edge

An edge `(from_task, to_task, type)` where `type ∈ {finish-to-start, start-to-start, data}`.

**Constraint:** Edges are append-only. They are never removed from the admitted set `S`.

### E5 — Claim

A signed record that an agent intends to execute a task.

| Field | Type | Description |
|---|---|---|
| `id` | content-addressed | Unique identifier |
| `task_id` | reference | The claimed task |
| `agent` | Principal | The claiming agent |
| `lease_until` | timestamp | When the claim expires if not completed |
| `signature` | signature | Signed by the agent |

**Constraint:** A claim must be issued by an eligible agent (see §3, Operation 2).

### E6 — Completion

A record that a task has been executed.

| Field | Type | Description |
|---|---|---|
| `id` | content-addressed | Unique identifier |
| `task_id` | reference | The completed task |
| `agent` | Principal | The executing agent |
| `result_hash` | content-addressed | Hash of the result |
| `evidence` | optional reference | Evidence in the AetherProof sense |

**Constraint:** A completion's `result_hash` must be content-addressed, so that duplicate execution produces the same hash (deduplication).

### E7 — Capability Record

A record that an agent has a capability.

| Field | Type | Description |
|---|---|---|
| `id` | content-addressed | Unique identifier |
| `agent` | Principal | The capable agent |
| `capability` | Capability | The capability |
| `authority` | Principal | Who attested the capability |
| `valid_until` | optional timestamp | Expiry |

**Constraint:** Only an authority can issue a capability record.

---

## §3 Operations

Five operations are required. Each is specified at the level needed to design tests.

### Op1 — Decompose

**Signature:** `decompose(goal, authority_ranks, generator) → decomposition_delta`

**Pre-conditions:**
- `goal` is a valid Goal (E1)
- The issuer has the authority to decompose `goal`
- The generator produces a valid Decomposition (E3)

**Post-conditions:**
- A decomposition delta is appended to `S`
- The delta records the issuer, the generator identity, and the task set

**Constraints:**
- The admission verdict on a decomposition delta is a deterministic function of the delta and its causal closure. It does **not** re-run the generator.
- If multiple decompositions of the same goal are admitted, the canonical one is selected by a deterministic rule (see P1 in §4).

### Op2 — Assign

**Signature:** `assign(task, capability_records, authority, revocations) → claim_delta`

**Pre-conditions:**
- `task` is a valid Task (E2)
- There exists at least one eligible agent

**Eligibility predicate (from paper §3.2, Def. 2):**

```

Elig(a, t; S) = [κ(t) ⊆ cap_a(S)] ∧ Auth(a, t; S) ∧ ¬Revoked(a; S)

```

where:
- `κ(t)` is the required capabilities for `t`
- `cap_a(S)` is agent `a`'s capability set in the admitted state `S`
- `Auth(a, t; S)` is the authorization predicate from AetherGovern
- `Revoked(a; S)` is the revocation predicate at the relevant frontier

**Preferred assignee:**

```

Assign(t; S) = arg min_{a ∈ E(t; S)} h(t, a)

```

where `h` is a hash function modelled as a random oracle.

**Post-conditions:**
- A claim delta is appended to `S`
- The claim has a `lease_until` timestamp

**Constraints:**
- `Assign` is deterministic: two nodes with the same `S` compute the same preferred assignee.
- `Assign` is **view-sensitive**: two nodes with different `S` may compute different preferred assignees. This is the origin of the F4 difficulty.

### Op3 — Schedule

**Signature:** `schedule(materialized_graph, claims, completions, mode) → schedule_hints`

**Pre-conditions:**
- The materialized graph `G*(S)` is acyclic
- There is at least one ready task

**Ready predicate:**
- A task is ready when every predecessor edge in `G*(S)` is satisfied according to its type.

**Post-conditions:**
- A schedule hint is computed as a deterministic function of `S`
- The hint is **not** an authoritative schedule; it is a suggestion that each agent may use to order its own work

**Constraints:**
- The schedule hint respects `G*(S)`
- Feasibility (not optimality) is the requirement

### Op4 — Track

**Signature:** `track(task_deltas, edge_deltas) → materialized_graph`

**Pre-conditions:**
- All referenced tasks are admitted
- All edges reference admitted tasks (or are held until they are)

**Materialization rule (from paper §3.3, Def. 3):**

- `G(S)` is the raw graph (union of all admitted edges)
- `G*(S)` is the acyclic materialization of `G(S)`
- A deterministic cycle-breaking rule `ρ` is applied to `G(S)` to obtain `G*(S)`

**Post-conditions:**
- `G*(S)` is acyclic
- `G*(S)` is a deterministic function of `S`

**Constraints:**
- `G(S)` only grows (edges are never removed)
- `G*(S)` is a function of `G(S)`, so it converges under delivery

### Op5 — Route

**Signature:** `route(capability_adverts, membership) → delivery_receipts`

**Pre-conditions:**
- The task has an assigned agent
- The assigned agent's location is known (or discoverable)

**Three options (from paper §6.5):**

| Option | State per node | Delivery | Risk |
|---|---|---|---|
| Full replication | All of `S` | Immediate once disseminated | Scale |
| Capability-scoped dissemination | Own capability classes | Gossip within the class | Subscription trust |
| Structured lookup | Routing table + owned keys | Logarithmic hops | Churn, Sybil |

**Constraints:**
- The choice of option is a **scope decision**, not a commitment
- If option 1 is chosen, L5 (Routing) collapses into AetherMesh and R5 (Routing) may be vacuous

---

## §4 Questions the Specification Must Answer

Before we can define invariants (Phase 2), the specification must answer seven questions.

### Q1 — Canonical decomposition

When several decompositions of the same goal are admitted, which one is canonical?

**Proposed answer (from paper §3.5.1, P1):**
- Let `Dec(g; S)` be the set of admitted decomposition deltas for goal `g`.
- Let `≤` be a total order on decompositions (for example, by authority rank, then by content hash).
- The canonical decomposition is `can(g; S) = min_{≤} Dec(g; S)`.

**Constraint:** `can(g; S)` must be computable from `S` alone, without consulting the verifier's local model.

### Q2 — Eligibility

What makes an agent eligible for a task?

**Proposed answer:** The eligibility predicate `Elig(a, t; S)` from Op2.

**Open:** What does "capability" mean? (Declared? Attested? Proven?) — This is Q5 in the paper.

### Q3 — Weak vs. strong exclusivity

Which tasks require strong exclusivity (at most one executor), and which tolerate weak exclusivity (duplicates deduplicated)?

**Proposed answer (from paper §4.5):**
- **Weak exclusivity** is the default. Tasks are expected to be idempotent or compensable; duplicates are deduplicated by content-addressed result hashes.
- **Strong exclusivity** is required only for tasks whose effects are neither idempotent nor compensable. This requires a bounded agreement step (committee-based).

**Constraint:** The specification must state which tasks are in which class.

### Q4 — Coordination window

What is the lower bound on the window between detecting a coordination fault and enforcing its correction?

**Proposed answer (from paper §3.4, P2):**
```

Δt_window(X, φ) ≥ t_form + t_prop(X) + t_queue(X) + t_verify(X)

```

where the terms are:
- `t_form`: time to form the corrective record
- `t_prop(X)`: time for it to reach node `X`
- `t_queue(X)`: time at `X` to queue it
- `t_verify(X)`: time at `X` to verify it

**Constraint:** The window is strictly positive. No design can eliminate it.

### Q5 — Monotone vs. non-monotone functions

Which orchestration functions can be realized without agreement, and which cannot?

**Proposed answer (from paper §4.5, Table 4.2):**

| Function | Monotone in `S`? | Coordination-free? |
|---|---|---|
| Register a capability record | Yes | Yes |
| Declare a goal | Yes | Yes |
| Record a decomposition | Yes | Yes |
| Select canonical decomposition | Semilattice (min) | Yes |
| Record a dependency edge | Yes | Yes |
| Materialize `G*(S)` | No | Yes (as a function of `S`) |
| Compute preferred assignee | No | Yes (as a function of `S`) |
| Record a claim | Yes | Yes |
| **Enforce at-most-one executor** | **No** | **No** |
| Record completion | Yes | Yes |

**Constraint:** The one row that cannot be coordination-free — enforcing at-most-one executor — is the core of F4.

### Q6 — Materialization

How is the acyclic materialized graph `G*(S)` derived from the raw graph `G(S)`?

**Proposed answer (from paper §3.3, Def. 3, Appendix B.5):**
- Compute the strongly connected components of `G(S)`
- For each component containing a cycle, repeatedly remove the edge of greatest id among the edges inside the component
- Recompute components of the remainder, until none contains a cycle

**Constraint:** The output must be a deterministic function of `S`.

### Q7 — Scope condition for routing

When is L5 (Routing) a distinct layer vs. vacuous under full replication?

**Proposed answer (from paper §6.5):**
- If every node holds the full state `S`, then the assignee learns of its tasks by ordinary dissemination, and L5 is nearly vacuous.
- L5 becomes a distinct layer only under capability-scoped dissemination or structured lookup.

**Constraint:** The specification must state the intended deployment mode.

---

## §5 What This Document Does Not Assume

This specification deliberately leaves the following open:

- **CRDT:** Not assumed. The monotone functions may be realized by any convergent data structure.
- **Gossip:** Not assumed. Delivery may be by any convergent mechanism.
- **BFT:** Not assumed. Byzantine behaviour is a separate threat model (Q6 in the paper).
- **AetherMesh:** Not assumed as the substrate. It is a candidate.
- **Number of tests:** Not assumed. The number will be determined by the invariants (Phase 2) and the test design (Phase 3).
- **107 tests:** This number from the v0.1.0 paper is a **hypothesis**, not a commitment.

These are decisions for Phases 2–4, based on what the specification and invariants require.

---

## §6 Interface with the Aether Family

The six interfaces from the v0.1.0 paper, restated as specification-level requirements.

### I1 — AetherGit

| Direction | Requirement |
|---|---|
| Requires | Append-only store for orchestration deltas; result hashes |
| Provides | Goal, decomposition, claim, completion records |

**Constraint:** The store must be append-only and content-addressed.

### I2 — AetherFlow

| Direction | Requirement |
|---|---|
| Requires | Verification outcomes; remediation signals |
| Provides | Plans and expected structure of work |

**Constraint:** AetherFlow acts after work exists; AetherOrchestrate acts before. The interface is the handoff.

### I3 — AetherProof

| Direction | Requirement |
|---|---|
| Requires | Specifications; evidence; certificates |
| Provides | Acceptance predicates; plan certificates |

**Constraint:** The acceptance predicate `Acc` (from E3) must be expressible in AetherProof's specification language.

### I4 — AetherMesh

| Direction | Requirement |
|---|---|
| Requires | Convergent propagation; A6 (admission determinism) |
| Provides | Orchestration deltas; materialization functions |

**Constraint:** Every orchestration delta must be admitted by AetherMesh's admission rule, and every function of `S` must satisfy A6.

**F4 risk:** This is the hardest interface. If AetherMesh cannot express the materialization function `G*(S)`, then L4 (Dependency Tracking) must be implemented elsewhere.

### I5 — AetherGovern

| Direction | Requirement |
|---|---|
| Requires | Authorization; revocation |
| Provides | Takeover triggers; authority-rank use |

**Constraint:** The `Auth` and `Revoked` predicates (from Op2) must be supplied by AetherGovern.

### I6 — AetherRuntime

| Direction | Requirement |
|---|---|
| Requires | Liveness telemetry; anomaly observations |
| Provides | Re-planning signals |

**Constraint:** A halt order from AetherRuntime voids the halted agent's claims, triggering re-assignment.

---

## §7 Deliverables of Phase 1

This document is the deliverable of Phase 1. It will be reviewed before Phase 2 begins.

| Deliverable | Status |
|---|---|
| Entities defined | ✅ 7 |
| Operations defined | ✅ 5 |
| Questions answered | ✅ 7 (with proposed answers, open items noted) |
| Assumptions stated | ✅ explicit non-assumptions |
| Interfaces specified | ✅ 6 |

**Open items for Phase 2:**
- Q2: What does "capability" mean? (declared? attested? proven?)
- Q3: Which tasks require strong exclusivity?
- Q7: What is the intended deployment mode (full replication vs. partial)?

**Next phase:** Phase 2 — Invariant Definition.
