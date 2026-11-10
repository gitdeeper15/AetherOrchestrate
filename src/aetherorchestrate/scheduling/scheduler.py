"""L3 — Scheduling (when tasks run)."""

from __future__ import annotations

from dataclasses import dataclass, field
from ..models import Task, DependencyEdge, DependencyType


@dataclass
class ScheduleResult:
    order: list[str] = field(default_factory=list)
    feasible: bool = False
    note: str = ""


def schedule(tasks: list[Task], edges: list[DependencyEdge]) -> ScheduleResult:
    """Compute a schedule hint (deterministic function of S)."""
    task_ids = {t.id for t in tasks}
    adj: dict[str, list[str]] = {tid: [] for tid in task_ids}
    indeg: dict[str, int] = {tid: 0 for tid in task_ids}
    for e in edges:
        if e.from_task in task_ids and e.to_task in task_ids:
            adj[e.from_task].append(e.to_task)
            indeg[e.to_task] += 1

    queue = sorted([t for t, d in indeg.items() if d == 0])
    order = []
    while queue:
        cur = queue.pop(0)
        order.append(cur)
        for nxt in sorted(adj[cur]):
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
                queue.sort()
    feasible = len(order) == len(task_ids)
    return ScheduleResult(
        order=order,
        feasible=feasible,
        note="feasible" if feasible else "cycle detected",
    )
