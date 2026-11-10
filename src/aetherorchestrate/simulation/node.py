"""Simulated node."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Node:
    id: str
    admitted: set[str] = field(default_factory=set)  # delta ids
    claims: list[str] = field(default_factory=list)
    revocations: set[str] = field(default_factory=set)
    is_byzantine: bool = False

    def admit(self, delta_id: str) -> None:
        self.admitted.add(delta_id)

    def has(self, delta_id: str) -> bool:
        return delta_id in self.admitted
