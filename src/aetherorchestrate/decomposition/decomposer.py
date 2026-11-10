"""L1 — Decomposition (goal → tasks)."""

from __future__ import annotations

from dataclasses import dataclass, field
from ..models import Goal, Task, Decomposition


@dataclass
class DecompositionResult:
    goal: Goal
    decomposition: Decomposition
    valid: bool = False
    note: str = ""


def decompose(goal: Goal, hint: str = "") -> DecompositionResult:
    """Decompose a goal into tasks (trivial decomposition)."""
    task = Task(goal_id=goal.id, requires=frozenset(), acceptance=goal.acceptance)
    decomp = Decomposition(
        goal_id=goal.id,
        tasks=[task],
        edges=[],
        kappa={task.id: frozenset()},
        acceptance=goal.acceptance,
    )
    return DecompositionResult(
        goal=goal,
        decomposition=decomp,
        valid=decomp.is_acyclic(),
        note="trivial decomposition" if not hint else "trivial (hint ignored)",
    )
