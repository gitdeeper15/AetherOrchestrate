# AetherOrchestrate: A Falsification-First Investigation of Decentralized Orchestration in the Aether Family

---

**Registration DOI:** [10.17605/OSF.IO/2F7TZ](https://doi.org/10.17605/OSF.IO/2F7TZ)
**Registration Type:** OSF Preregistration
**Registry:** OSF Registries
**Date Created:** Nov 10, 2026, 3:03 AM
**Date Registered:** Nov 10, 2026, 3:03 AM
**Associated Project:** [https://osf.io/8beur](https://osf.io/8beur)
**License:** CC-BY Attribution 4.0 International
**Contributor:** Samir Baladi

---

## Data / Analytic Code / Materials / Papers / Supplements

The following files were attached to this registration:

**Papers:**
- `AetherOrchestrate_Research_Paper.pdf` (v0.1.0, 36 pages)
- `README.md`
- `report.md`

**Materials:**
- `TESTS.md`
- `INVARIANTS.md`
- `SIMULATOR.md`
- `RESULTS.md`
- `RELEASE.md`

**Note:** The v2.0.0 reference implementation (`src/aetherorchestrate/`, `tests/`, `experiments/`) is described in the project's README but is not part of this registration.

---

## Overview

### Research questions or hypotheses

**Central question:**

Is there a set of requirements for goal decomposition, task assignment, scheduling, dependency tracking, and routing in multi-agent software systems that (i) is not already specified by the six existing dimensions, (ii) does not reduce to verification or to governance, (iii) can be specified without reintroducing a central authority, and (iv) yields an observable benefit over existing mechanisms?

**Hypotheses (five failure conditions):**

- **F1 (Non-redundancy):** Some orchestration requirement among R1–R6 is not met by the six existing dimensions, even with one bounded, localized extension to a single dimension.
- **F2 (Orthogonality to verification):** Orchestration decisions cannot be reduced to proof obligations in AetherProof without loss.
- **F3 (Boundary with governance):** In a decentralized setting, orchestration is distinct from governance.
- **F4 (Decentralizability):** Orchestration can be specified without a trusted central authority and without violating AetherMesh's determinism requirement (assumption A6).
- **F5 (Observable benefit):** There exist scenario classes in which the family with orchestration outperforms the family without it on a pre-specified metric.

**Propositions (stated with proof sketches, not machine-checked):**

- **P1 (Determinism of Local Decomposition):** If admission of a decomposition delta is a deterministic function of the delta and its causal closure, decomposition deltas are inflationary additions to `S`, and each node selects the canonical decomposition by a deterministic rule, then (1) admission satisfies A6 and (2) once all deltas are delivered, every honest node selects the same canonical decomposition.
- **P2 (Irreducible Coordination Window):** In any decentralized coordination protocol, the coordination window at an honest node is bounded below by the time to form the corrective record, propagate it, and verify it. The window is strictly positive.

**Six requirements (R1–R6):**

- **R1 — Goal decomposition:** a goal can be decomposed into a DAG of tasks.
- **R2 — Task assignment:** each task can be assigned to a capable agent.
- **R3 — Scheduling:** tasks can be ordered in time respecting dependencies.
- **R4 — Dependency tracking:** the task DAG can be maintained under concurrent updates.
- **R5 — Routing:** each task can be delivered to its executor without a central router.
- **R6 — Partition tolerance:** decomposition, assignment, scheduling, and routing remain possible when nodes are disconnected.

### Foreknowledge of data or evidence

Data does not yet exist. No part of the data that will be used for this analysis plan exists, and no part will be generated until after this plan is registered.

### Explanation of foreknowledge and managing unintended influences

The v0.1.0 paper is a specification-level investigation. No data exists, and no data was generated for the paper.

A reference implementation (v2.0.0) was built after the paper was published. It uses simulated data only. The v2.0.0 implementation is described in the project's README and is not part of this registration.

To reduce the risk of unintended influences on analysis plans:
- The failure conditions (F1–F5) and requirements (R1–R6) were stated before the candidate was described.
- The propositions (P1–P2) are stated as proof sketches, not as machine-checked proofs.
- The evaluation design (M1–M9, B1–B5, S1–S6) was specified in advance.
- The reference implementation (v2.0.0) was built through a seven-phase methodology (Specification → Invariants → Test Design → Simulator → Tests → Experiments → Release) to avoid building code based on untested assumptions.
- The number 107 tests from the v0.1.0 paper is treated as a hypothesis, not a commitment. The actual number (39) was determined by the invariants.
- CRDT, gossip, BFT, and AetherMesh were not assumed; they are candidates, not commitments.

---

## Research Design

### Study type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context.

### Intention for causal interpretation

**No causal relationship inferred:** This study is not intended to inform a causal relationship.

### Blinding of experimental treatments

No blinding is involved.

### Additional blinding during research or analysis

No blinding is involved. The simulation study (v2.0.0) does not involve human subjects or treatments that require blinding.

To reduce bias:
- Failure conditions (F1–F5) and requirements (R1–R6) were stated before the candidate was described.
- The evaluation design (M1–M9, B1–B5, S1–S6) was specified in advance.
- The seven-phase methodology (Specification → Invariants → Test Design → Simulator → Tests → Experiments → Release) was followed to avoid building code based on untested assumptions.
- CRDT, gossip, BFT, and AetherMesh were not assumed; they are candidates, not commitments.
- The number 107 tests from the v0.1.0 paper is treated as a hypothesis, not a commitment. The actual number (39) was determined by the invariants.

### Study design

The v0.1.0 paper is a specification-level investigation. It has no experimental design in the traditional sense: no subjects, no treatments, no randomization.

**The paper's design is a falsification-first procedure:**

1. State the failure conditions (F1–F5) before describing the candidate.
2. State the requirements (R1–R6) that any candidate must meet.
3. Describe the candidate (AetherOrchestrate) as a five-layer architecture (decomposition, assignment, scheduling, dependency tracking, routing).
4. State two propositions (P1–P2) with proof sketches.
5. Assess each failure condition by argument, with stated reservations.
6. Propose an evaluation design (M1–M9, B1–B5, S1–S6) for future work.

A reference implementation (v2.0.0) was built after the paper was published. It uses simulated data only. The v2.0.0 implementation is described in the project's README and is not part of this registration.

**The seven-phase methodology followed in v2.0.0:**

1. Architectural Specification (`v2.0.0/SPECIFICATION.md`)
2. Invariant Definition (`v2.0.0/INVARIANTS.md`)
3. Test Design (`v2.0.0/TESTS.md`)
4. Simulator Implementation (`src/aetherorchestrate/`)
5. Test Execution (`tests/`)
6. Experiments (`experiments/`)
7. Release (`v2.0.0/RELEASE.md`)

The number 107 tests from the v0.1.0 paper is a hypothesis, not a commitment. The actual number (39) was determined by the invariants (Phase 2) and the test design (Phase 3).

**Attached files:** `AetherOrchestrate_Research_Paper.pdf`, `README.md`, `report.md`

### Randomization

No data.

---

## Sampling

### Data collection procedures

Not applicable. This registration covers the v0.1.0 paper, which is a specification-level investigation. No data was collected, and no sampling strategy was used.

A reference implementation (v2.0.0) was built after the paper was published. It uses simulated data only. The v2.0.0 implementation is described in the project's README and is not part of this registration.

The paper's "data" is the analysis of the six existing Aether preprints (AetherGit, AetherFlow, AetherProof, AetherMesh, AetherGovern, AetherRuntime), read by the author. No sampling frame, no recruiting, no inclusion/exclusion criteria, no geographic region, no data collection duration.

### Data collection procedures - File upload

`RESULTS.md`, `TESTS.md`, `INVARIANTS.md`, `SIMULATOR.md`

### Sample size

Not applicable. This registration covers a specification-level investigation with no data collection and no sample.

The v2.0.0 reference implementation uses simulated data:
- 10 goals for decomposition accuracy
- 100 tasks across 10 agents for assignment fairness
- 5 fault scenarios for coordination window

These are not part of this registration.

### Sample size rationale

Not applicable. No sample size was planned.

For the v2.0.0 simulation:
- 10 goals: enough to test the trivial decomposition (all produce 1 task each)
- 100 tasks / 10 agents: Jain fairness index converges to 0.88 (expected 0.92)
- 5 scenarios: fast-fault, slow-fault, partition, byzantine-delay, worst-case

### Starting and stopping rules

Not applicable. No data collection was performed.

For the v2.0.0 simulation:
- Start: when the seven-phase methodology reached Phase 5 (Test Execution)
- Stop: when all 39 tests pass and 3 experiments are executed
- No pilot testing, no data collection phases

---

## Variables

### Manipulated variables

None. This registration covers a specification-level investigation with no experimental manipulation.

For the v2.0.0 simulation (not part of this registration):
- No manipulated variables
- The simulator uses fixed parameters: agent counts, task counts, fault scenarios

### Measured variables

None. This registration covers a specification-level investigation with no measured variables.

For the v2.0.0 simulation (not part of this registration), the measured variables are:
- M1: Decomposition accuracy (fraction of goals decomposed correctly)
- M2: False-positive rate (not measured in v2.0.0; overlaps AetherRuntime)
- M4: Assignment fairness (Jain fairness index)
- M8: Coordination window (Δt_window = t_form + t_prop + t_queue + t_verify)
- M9: Convergence preservation (count of runs in which honest nodes diverge; must be zero)

### Measured variables - File upload

No files selected.

### Indices

No indices are defined in the v0.1.0 paper.

For the v2.0.0 simulation (not part of this registration):
- Jain fairness index: J = (Σ x_i)^2 / (m · Σ x_i^2), where x_i is the load of agent i
- Coordination window: Δt_window = t_form + t_prop + t_queue + t_verify
- Both are simple formulas, not composite indices

### Indices - File upload

No files selected.

---

## Analysis Plan

### Statistical models

Not applicable. The v0.1.0 paper is a specification-level investigation. It does not use statistical models.

The paper's "analysis" is:
- A comparison of the six existing Aether preprints (AetherGit, AetherFlow, AetherProof, AetherMesh, AetherGovern, AetherRuntime) against six requirements (R1–R6).
- An assessment of five failure conditions (F1–F5) by argument, with stated reservations.
- Two propositions (P1–P2) with proof sketches (not machine-checked).

No statistical inference is performed.

For the v2.0.0 simulation (not part of this registration), the analyses are:
- Decomposition accuracy: count of tasks per goal, mean over 10 goals
- Assignment fairness: Jain fairness index J = (Σ x_i)^2 / (m · Σ x_i^2), compared to the analytical formula J ≈ n/(n+m−1)
- Coordination window: sum of four components, checked for positivity across 5 scenarios

### Statistical models - File upload

`RELEASE.md`

### Transformations

No transformations are performed. There are no categorical variables to code, no centering, no recoding.

For the v2.0.0 simulation:
- Agent identifiers are hashed (SHA-256) for assignment; the hash is used as-is, not transformed.
- The coordination window is a sum of raw times, not transformed.

### Inference criteria

No inferential statistics are used in v0.1.0.

For the v2.0.0 simulation (not part of this registration):
- Decomposition accuracy: "all acyclic" (boolean), "all valid" (boolean)
- Assignment fairness: Jain index compared to analytical formula; a deviation < 10% is considered acceptable
- Coordination window: "all positive" (boolean), min/max reported
- No p-values, no Bayes factors, no model-fit indices

### Data inclusion and exclusion

Not applicable. No data is collected or analyzed in v0.1.0.

For the v2.0.0 simulation:
- All 10 goals are included.
- All 100 tasks are included.
- All 5 fault scenarios are included.
- No outliers are excluded.

### Missing data

Not applicable. No data is collected or analyzed in v0.1.0.

For the v2.0.0 simulation:
- No missing data.
- All simulations are deterministic given the seed.

### Other planned analysis

Not applicable. No additional analysis is planned for v0.1.0.

For the v2.0.0 simulation (not part of this registration):
- Ablation: remove each layer in turn to test whether it is needed.
- Sensitivity: vary agent count, task count, fault scenario parameters.
- Comparison against baselines B1–B5 (not executed in v2.0.0).

---

## Other

### Context and additional information

This registration covers the v0.1.0 paper of AetherOrchestrate, the seventh functional dimension (provisional) of the Aether family.

AetherOrchestrate is a falsification-first investigation of whether a decentralized orchestration gap genuinely exists in the Aether family, or whether it is already covered by the six existing dimensions:

- AetherGit (storage and versioning)
- AetherFlow (integration and post-merge verification)
- AetherProof (specification and evidence)
- AetherMesh (distribution and consistency)
- AetherGovern (authority and policy)
- AetherRuntime (monitoring and runtime assurance)

The paper states five failure conditions (F1–F5) and six requirements (R1–R6) before describing the candidate. It specifies a five-layer architecture (decomposition, assignment, scheduling, dependency tracking, routing) and two propositions (P1–P2) with proof sketches.

A reference implementation (v2.0.0) was built after the paper was published. It follows a seven-phase methodology:

1. Architectural Specification
2. Invariant Definition
3. Test Design
4. Simulator Implementation
5. Test Execution
6. Experiments
7. Release

The v2.0.0 implementation has 7 modules, 39 tests, and 3 experiments. It uses simulated data only. No real-world deployment has been evaluated.

The v2.0.0 implementation is described in the project's README and is not part of this registration.

**Notable decisions:**

- CRDT, gossip, BFT, and AetherMesh are not assumed; they are candidates, not commitments.
- The number 107 tests from the v0.1.0 paper is a hypothesis, not a commitment. The actual number (39) was determined by the invariants.
- The final project structure (single, dual, triple, or quadruple) is undetermined.
- The paper is not peer reviewed.

**Related records:**

- Zenodo (v0.1.0): https://doi.org/10.5281/zenodo.24095399
- Figshare (preprint): https://doi.org/10.6084/m9.figshare.34963687
- GitHub (code): https://github.com/gitdeeper15/aetherorchestrate
- Website: https://aetherorchestrate.netlify.app
- ORCID: https://orcid.org/0009-0003-8903-0029

---

## Metadata

### Contributors

Samir Baladi

### Resource type

No resource type

### Description

AetherOrchestrate is the seventh functional dimension (provisional) of the Aether family. It investigates whether a decentralized orchestration gap genuinely exists, or whether it is already covered by the six existing dimensions: AetherGit (storage), AetherFlow (integration), AetherProof (verification), AetherMesh (distribution), AetherGovern (governance), and AetherRuntime (runtime assurance).

The investigation follows a falsification-first methodology: five failure conditions (F1–F5) are stated before the candidate is described. F1–F4 are not falsified by argument, each with a stated reservation; F5 (observable benefit) is untested. No real-world deployment has been evaluated.

This is a formal architecture proposal plus a reference implementation (v2.0.0): 7 modules, 39 tests, 3 experiments (simulated data).

Status: not peer reviewed.

### Registration Type

OSF Preregistration

### Registry

OSF Registries

### Associated project

https://osf.io/8beur

### Date Created

Nov 10, 2026, 3:03 AM

### Date registered

Nov 10, 2026, 3:03 AM

### Subjects

- Artificial Intelligence and Robotics
- Software Engineering
- Computer Sciences
- Physical Sciences and Mathematics

### Tags

- aether family
- AetherOrchestrate
- decentralized orchestration
- decentralized systems
- dependency tracking
- falsification
- multi-agent systems
- routing
- scheduling
- task assignment
- task decomposition

### Affiliated Institutions

No affiliated institutions

### Funder Names

No information

### Language

No language

### License

CC-BY Attribution 4.0 International

### Registration DOI

10.17605/OSF.IO/2F7TZ

---

## Citations

### APA

Baladi, S. (2026, November 10). AetherOrchestrate: A Falsification-First Investigation of Decentralized Orchestration in the Aether Family. OSF. https://doi.org/10.17605/OSF.IO/2F7TZ

### MLA

Baladi, Samir. "AetherOrchestrate: A Falsification-First Investigation of Decentralized Orchestration in the Aether Family." OSF, 10 Nov. 2026. Web.

### Chicago

Baladi, Samir. 2026. "AetherOrchestrate: A Falsification-First Investigation of Decentralized Orchestration in the Aether Family." OSF. November 10. doi:10.17605/OSF.IO/2F7TZ.

### BibTeX

```bibtex
@misc{baladi2026aetherorchestrate_osf,
  author       = {Baladi, Samir},
  title        = {{AetherOrchestrate: A Falsification-First Investigation of Decentralized Orchestration in the Aether Family}},
  year         = {2026},
  month        = nov,
  day          = {10},
  publisher    = {OSF},
  doi          = {10.17605/OSF.IO/2F7TZ},
  url          = {https://doi.org/10.17605/OSF.IO/2F7TZ},
  note         = {OSF Preregistration. Associated project: https://osf.io/8beur}
}
```

---

Source: Center for Open Science · OSF Registries
Retrieved: 2026-11-10
