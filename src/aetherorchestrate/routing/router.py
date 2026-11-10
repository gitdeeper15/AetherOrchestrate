"""L5 — Routing (task → executor)."""

from __future__ import annotations

from dataclasses import dataclass, field
from ..models import Task, Claim


@dataclass
class RouteResult:
    delivered: dict[str, bool] = field(default_factory=dict)
    complete: bool = False
    note: str = ""


def route(tasks: list[Task], claims: list[Claim]) -> RouteResult:
    """Route tasks to their assignees (direct routing)."""
    claim_by_task = {c.task_id: c for c in claims if c.is_active()}
    delivered = {}
    for t in tasks:
        c = claim_by_task.get(t.id)
        delivered[t.id] = c is not None and c.agent != ""
    return RouteResult(
        delivered=delivered,
        complete=all(delivered.values()) if delivered else False,
        note="direct routing",
    )
