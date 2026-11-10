# Changelog

All notable changes to AetherOrchestrate are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] — 2026-11-10

**Reference implementation.** Built through a seven-phase methodology.

### Added

**Phase 1 — Architectural Specification**
- 7 entities (Goal, Task, Decomposition, DependencyEdge, Claim, Completion, CapabilityRecord)
- 5 operations (Decompose, Assign, Schedule, Track, Route)
- 7 open questions answered

**Phase 2 — Invariant Definition**
- 10 invariants (I1–I10)

**Phase 3 — Test Design**
- 39 tests designed (number determined by invariants, not assumed)

**Phase 4 — Simulator Implementation**
- `src/aetherorchestrate/` — 7 modules, ~561 lines
- `models.py` — 7 entities
- `decomposition/`, `assignment/`, `scheduling/`, `dependencies/`, `routing/` — 5 layers
- `simulation/` — Network, Node, Testbed
- `cli.py` — CLI

**Phase 5 — Test Execution**
- 39 tests, all pass

**Phase 6 — Experiments**
- Exp1: Decomposition Accuracy (10 goals, all acyclic)
- Exp2: Assignment Fairness (Jain index 0.8803 vs. formula 0.9174)
- Exp3: Coordination Window (5 scenarios, all positive)

**Phase 7 — Release**
- Version: 2.0.0

### Not implemented (deferred)

- I3' — Strong exclusivity (requires bounded agreement)
- I5 — Completion readiness (requires verification layer)
- I7 — Canonical convergence under full delivery (requires full delivery simulation)
- CRDT, gossip, BFT — not assumed, not implemented
- Real-world deployment — not evaluated

### Changed from v0.1.0

- Number of tests: 107 (hypothesis) → 39 (determined by invariants)
- CRDT/gossip/BFT: no longer assumed
- AetherMesh: no longer assumed as substrate

---

## [0.1.0] — 2026-11-09

### Planned — v2.0.0 (Phases 1–7)

Following a seven-phase methodology:

1. **Architectural Specification** — convert the v0.1.0 hypothesis into operational specification.
2. **Invariant Definition** — identify properties that must never be violated.
3. **Test Design** — design the test suite (number determined by invariants, not assumed).
4. **Simulator Implementation** — build the simulator that implements the specification.
5. **Test Execution** — execute the tests.
6. **Experiments** — run the three experiments and analyze results.
7. **Release** — decide version based on results.

**Important:** CRDT, gossip, BFT, and AetherMesh are candidates, not commitments.

---

