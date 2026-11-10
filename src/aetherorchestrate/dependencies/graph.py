"""L4 — Dependency tracking (task DAG)."""

from __future__ import annotations

from dataclasses import dataclass, field
from collections import defaultdict
from ..models import DependencyEdge


@dataclass
class DependencyGraph:
    nodes: set[str] = field(default_factory=set)
    edges: list[DependencyEdge] = field(default_factory=list)

    def add_edge(self, edge: DependencyEdge) -> None:
        self.nodes.add(edge.from_task)
        self.nodes.add(edge.to_task)
        self.edges.append(edge)


def build_graph(edges: list[DependencyEdge]) -> DependencyGraph:
    g = DependencyGraph()
    for e in edges:
        g.add_edge(e)
    return g


def _has_cycle(nodes: set[str], edges: list[DependencyEdge]) -> bool:
    adj = defaultdict(list)
    indeg = {n: 0 for n in nodes}
    for e in edges:
        adj[e.from_task].append(e.to_task)
        indeg[e.to_task] = indeg.get(e.to_task, 0) + 1
    queue = [n for n, d in indeg.items() if d == 0]
    visited = 0
    while queue:
        cur = queue.pop()
        visited += 1
        for nxt in adj[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return visited != len(nodes)


def materialize(g: DependencyGraph) -> DependencyGraph:
    """Return the acyclic materialization of g (deterministic cycle-breaking).

    Rule: repeatedly remove the edge with greatest id inside a cycle,
    until no cycle remains. Deterministic function of the edge set.
    """
    edges = list(g.edges)
    while _has_cycle(g.nodes, edges):
        # Find edges that participate in a cycle, remove the one with max id
        cyclic_edges = [e for e in edges if _has_cycle(g.nodes, edges)]
        if not cyclic_edges:
            break
        to_remove = max(cyclic_edges, key=lambda e: e.id)
        edges = [e for e in edges if e.id != to_remove.id]

    result = DependencyGraph(nodes=set(g.nodes))
    for e in edges:
        result.add_edge(e)
    return result
