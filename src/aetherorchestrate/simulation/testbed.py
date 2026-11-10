"""Simulation testbed."""

from __future__ import annotations

from dataclasses import dataclass, field
from .network import Network
from .node import Node


@dataclass
class Testbed:
    network: Network = field(default_factory=Network)
    nodes: dict[str, Node] = field(default_factory=dict)

    def add_node(self, node_id: str, byzantine: bool = False) -> Node:
        node = Node(id=node_id, is_byzantine=byzantine)
        self.nodes[node_id] = node
        self.network.add_node(node_id)
        return node

    def broadcast(self, src: str, delta_id: str) -> int:
        count = 0
        for dst, node in self.nodes.items():
            if dst == src:
                continue
            if self.network.can_reach(src, dst):
                node.admit(delta_id)
                count += 1
        return count

    def converge(self) -> bool:
        if not self.nodes:
            return True
        first = next(iter(self.nodes.values()))
        return all(n.admitted == first.admitted for n in self.nodes.values())
