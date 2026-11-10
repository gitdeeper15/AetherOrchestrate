"""AetherOrchestrate v2.0.0 — Core data models.

Implements the 7 entities from SPECIFICATION.md §2.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional
import hashlib
import uuid


# ═══════════════════════════════════════════════════════════════════════════
# Enums
# ═══════════════════════════════════════════════════════════════════════════


class TaskStatus(str, Enum):
    PENDING = "pending"
    ASSIGNED = "assigned"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class DependencyType(str, Enum):
    FINISH_TO_START = "finish-to-start"
    START_TO_START = "start-to-start"
    DATA = "data"


# ═══════════════════════════════════════════════════════════════════════════
# Entities
# ═══════════════════════════════════════════════════════════════════════════


def _content_id(*parts: str) -> str:
    """Content-addressed id from parts."""
    h = hashlib.sha256("|".join(parts).encode()).hexdigest()
    return h[:16]


@dataclass
class Goal:
    """E1 — Goal."""
    id: str = ""
    description: str = ""
    authority: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    acceptance: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = _content_id("goal", self.description, self.authority)


@dataclass
class Task:
    """E2 — Task."""
    id: str = ""
    goal_id: str = ""
    requires: frozenset[str] = frozenset()
    acceptance: str = ""
    duration: Optional[float] = None
    label: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = _content_id(
                "task",
                self.goal_id,
                self.label,
                str(sorted(self.requires)),
            )


@dataclass
class Decomposition:
    """E3 — Decomposition: (T, <, κ, Acc)."""
    id: str = ""
    goal_id: str = ""
    tasks: list[Task] = field(default_factory=list)
    edges: list[tuple[str, str]] = field(default_factory=list)  # (from_id, to_id)
    kappa: dict[str, frozenset[str]] = field(default_factory=dict)
    acceptance: str = ""

    def __post_init__(self):
        if not self.id:
            task_ids = sorted(t.id for t in self.tasks)
            self.id = _content_id("decomp", self.goal_id, ",".join(task_ids))

    def is_acyclic(self) -> bool:
        """Check that the < relation is acyclic (I2)."""
        from collections import defaultdict, deque
        adj = defaultdict(list)
        indeg = {t.id: 0 for t in self.tasks}
        for a, b in self.edges:
            adj[a].append(b)
            indeg[b] = indeg.get(b, 0) + 1
        queue = deque([t for t, d in indeg.items() if d == 0])
        visited = 0
        while queue:
            cur = queue.popleft()
            visited += 1
            for nxt in adj[cur]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    queue.append(nxt)
        return visited == len(indeg)


@dataclass
class DependencyEdge:
    """E4 — Dependency Edge."""
    id: str = ""
    from_task: str = ""
    to_task: str = ""
    type: DependencyType = DependencyType.FINISH_TO_START

    def __post_init__(self):
        if not self.id:
            self.id = _content_id("edge", self.from_task, self.to_task, self.type.value)


@dataclass
class Claim:
    """E5 — Claim."""
    id: str = ""
    task_id: str = ""
    agent: str = ""
    lease_until: datetime = field(default_factory=datetime.utcnow)
    signature: str = ""

    def __post_init__(self):
        if not self.id:
            self.id = _content_id("claim", self.task_id, self.agent, self.lease_until.isoformat())

    def is_active(self, now: Optional[datetime] = None) -> bool:
        now = now or datetime.utcnow()
        return now < self.lease_until


@dataclass
class Completion:
    """E6 — Completion."""
    id: str = ""
    task_id: str = ""
    agent: str = ""
    result_hash: str = ""
    evidence: Optional[str] = None
    completed_at: datetime = field(default_factory=datetime.utcnow)

    def __post_init__(self):
        if not self.id:
            self.id = _content_id("completion", self.task_id, self.agent, self.result_hash)


@dataclass
class CapabilityRecord:
    """E7 — Capability Record."""
    id: str = ""
    agent: str = ""
    capability: str = ""
    authority: str = ""
    valid_until: Optional[datetime] = None

    def __post_init__(self):
        if not self.id:
            self.id = _content_id("cap", self.agent, self.capability, self.authority)


# ═══════════════════════════════════════════════════════════════════════════
# Public API
# ═══════════════════════════════════════════════════════════════════════════

__all__ = [
    "TaskStatus",
    "DependencyType",
    "Goal",
    "Task",
    "Decomposition",
    "DependencyEdge",
    "Claim",
    "Completion",
    "CapabilityRecord",
]
