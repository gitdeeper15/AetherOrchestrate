"""L2 — Assignment (task → agent)."""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field
from ..models import Task, Claim, CapabilityRecord
from datetime import datetime, timedelta


@dataclass
class AssignmentResult:
    claim: Claim
    valid: bool = False
    note: str = ""


def _hash(task_id: str, agent: str) -> str:
    return hashlib.sha256(f"{task_id}|{agent}".encode()).hexdigest()


def eligible(task: Task, agents: list[str], capabilities: list[CapabilityRecord],
             revoked: set[str] = frozenset()) -> list[str]:
    """Return the list of eligible agents for a task."""
    capable = set()
    for cap in capabilities:
        if cap.capability in task.requires:
            capable.add(cap.agent)
    eligible_set = [a for a in agents if a in capable or not task.requires]
    return [a for a in eligible_set if a not in revoked]


def preferred_assignee(task: Task, agents: list[str], capabilities: list[CapabilityRecord],
                       revoked: set[str] = frozenset()) -> str:
    """Return the preferred assignee (deterministic, view-sensitive)."""
    elig = eligible(task, agents, capabilities, revoked)
    if not elig:
        return ""
    return min(elig, key=lambda a: _hash(task.id, a))


def assign(task: Task, agents: list[str], capabilities: list[CapabilityRecord],
           revoked: set[str] = frozenset(), lease_seconds: int = 60) -> AssignmentResult:
    """Assign a task to its preferred assignee."""
    agent = preferred_assignee(task, agents, capabilities, revoked)
    if not agent:
        return AssignmentResult(
            claim=Claim(task_id=task.id, agent="", lease_until=datetime.utcnow()),
            valid=False,
            note="no eligible agent",
        )
    claim = Claim(
        task_id=task.id,
        agent=agent,
        lease_until=datetime.utcnow() + timedelta(seconds=lease_seconds),
        signature=f"sig:{agent}:{task.id}",
    )
    return AssignmentResult(claim=claim, valid=True, note=f"assigned to {agent}")
