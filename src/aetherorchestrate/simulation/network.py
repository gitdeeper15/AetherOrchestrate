"""Simulated network."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Network:
    nodes: list[str] = field(default_factory=list)
    partitions: dict[str, set[str]] = field(default_factory=dict)

    def add_node(self, node_id: str) -> None:
        if node_id in self.nodes:
            return
        self.nodes.append(node_id)
        # كل العقد الموجودة يمكنها الوصول إلى العقدة الجديدة
        for existing in self.nodes:
            if existing == node_id:
                continue
            self.partitions.setdefault(existing, set()).add(node_id)
        # العقدة الجديدة يمكنها الوصول إلى كل العقد الموجودة
        self.partitions[node_id] = set(self.nodes) - {node_id}

    def can_reach(self, src: str, dst: str) -> bool:
        return dst in self.partitions.get(src, set())

    def partition(self, group_a: set[str], group_b: set[str]) -> None:
        for a in group_a:
            self.partitions[a] = set(group_a) - {a}
        for b in group_b:
            self.partitions[b] = set(group_b) - {b}

    def heal(self) -> None:
        for n in self.nodes:
            self.partitions[n] = set(self.nodes) - {n}
