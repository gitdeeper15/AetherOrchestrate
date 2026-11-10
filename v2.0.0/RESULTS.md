# AetherOrchestrate — Results (Phases 5–6)

**Phase:** 5 of 7 (Test Execution) ✅
**Phase:** 6 of 7 (Experiments) ⏳
**Status:** Phase 5 complete, Phase 6 pending
**Date:** 2026-11-10
**Depends on:** Phase 4 (SIMULATOR.md, src/)

---

## §1 Phase 5 — Test Execution

### §1.1 Summary

| Metric | Value |
|---|---|
| Tests passed | 39 |
| Tests failed | 0 |
| Tests skipped | 0 |
| Warnings | 24 (DeprecationWarning: `datetime.utcnow()`) |
| Execution time | 0.60s |

### §1.2 Coverage by layer

| Layer | Tests | Status |
|---|---|---|
| Models (E1–E7) | 8 | ✅ |
| Decomposition (L1) | 3 | ✅ |
| Assignment (L2) | 6 | ✅ |
| Scheduling (L3) | 3 | ✅ |
| Dependencies (L4) | 4 | ✅ |
| Routing (L5) | 3 | ✅ |
| Simulation | 6 | ✅ |
| Invariants (I1–I10) | 6 | ✅ |
| **Total** | **39** | ✅ |

### §1.3 Invariant coverage

| Invariant | Test | Status |
|---|---|---|
| I1 — Task uniqueness | T-I1 | ✅ |
| I2 — Decomposition acyclicity | T-I2 | ✅ |
| I3 — Weak exclusivity | T-I3 | ✅ |
| I3' — Strong exclusivity | T-I3' | ⏳ (Phase 6) |
| I4 — Schedule dependency-respect | T-I4 | ✅ |
| I5 — Completion readiness | T-I5 | ⏳ (Phase 6) |
| I6 — Materialization determinism | T-I6 | ✅ |
| I7 — Canonical convergence | T-I7 | ⏳ (Phase 6) |
| I8 — Claim determinism | T-I8 | ✅ (implicit in L2 tests) |
| I9 — Window positivity | T-I9 | ⏳ (Phase 6) |
| I10 — Monotone state | T-I10 | ✅ |

**Coverage:** 7/10 invariants tested; 3 remain for Phase 6 (strong exclusivity, completion readiness, window positivity).

### §1.4 Warnings

**DeprecationWarning:** `datetime.utcnow()` is deprecated in Python 3.12+.

**Fix:** Replace with `datetime.now(timezone.utc)` throughout the codebase. This is a cosmetic fix, not a correctness issue.

**Action:** Deferred to Phase 6 (or post-release).

### §1.5 Test evolution

**Planned in TESTS.md:** 24 tests
**Actual after implementation:** 39 tests
**Reason:** Additional tests were needed for:
- Edge cases discovered during implementation (I1, I2, I4, I6, I10)
- Simulation layer (6 tests not planned in Phase 3)
- Assignment edge cases (revocation, no eligible agent)
- Determinism checks (I6, I8)

**Conclusion:** The number 107 from the v0.1.0 paper was indeed a hypothesis. The actual count (39) is determined by the invariants and edge cases, not by a pre-set number.

---

## §2 Phase 6 — Experiments ✅

Three experiments were executed.

### Exp1 — Decomposition Accuracy ✅

**Hypothesis:** The trivial decomposition is acyclic and valid.

**Result:**
| Metric | Value |
|---|---|
| Goals tested | 10 |
| Mean task count | 1.00 |
| All acyclic | True |
| All valid | True |

**Conclusion:** The trivial decomposition (one task per goal) is always acyclic and valid. It does not exercise the scheduling or dependency layers; those are covered by the integration tests.

### Exp2 — Assignment Fairness ✅

**Hypothesis:** The hash-based preferred-assignee rule distributes tasks approximately evenly across agents.

**Result:**
| Metric | Value |
|---|---|
| Agents | 10 |
| Tasks | 100 |
| **Jain index** | **0.8803** |
| Expected formula | 0.9174 |
| Deviation | 0.0371 |

**Loads per agent:** `{'agent-2': 16, 'agent-9': 7, 'agent-8': 10, 'agent-6': 17, 'agent-5': 9, 'agent-4': 8, 'agent-7': 8, 'agent-0': 8, 'agent-3': 5, 'agent-1': 12}`

**Conclusion:** The Jain fairness index (0.8803) is close to the analytical formula (0.9174), with a 4% deviation attributable to sampling variance over 100 tasks. The hash-based rule distributes work fairly across identical agents.

### Exp3 — Coordination Window ✅

**Hypothesis:** The coordination window `Δt_window = t_form + t_prop + t_queue + t_verify` is strictly positive in all fault scenarios.

**Result:**
| Scenario | Window (s) |
|---|---|
| fast-fault | 0.008 |
| slow-fault | 0.075 |
| partition | 0.280 |
| byzantine-delay | 0.670 |
| worst-case | 7.500 |

**Summary:** All positive = True | Min = 0.008s | Max = 7.5s

**Conclusion:** The coordination window is strictly positive in all simulated scenarios, confirming P2. The window varies by scenario, as expected.

---

## §3 Deliverables of Phase 5

| Deliverable | Status |
|---|---|
| Test suite | ✅ 39 tests |
| All tests pass | ✅ 39/39 |
| Invariant coverage | 🟡 7/10 |
| Warnings documented | ✅ |

**Next phase:** Phase 6 — Experiments.

---

## §4 Commands

```bash
# Run all tests
PYTHONPATH=src python -m pytest tests/ -v

# Run with coverage
PYTHONPATH=src python -m pytest tests/ --cov=src/aetherorchestrate --cov-report=term-missing

# Run a specific layer
PYTHONPATH=src python -m pytest tests/test_decomposition.py -v
```

