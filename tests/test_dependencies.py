"""Tests for L4 — Dependency tracking."""

from aetherorchestrate.models import DependencyEdge, DependencyType
from aetherorchestrate.dependencies import build_graph, materialize


def test_build_graph_empty():
    g = build_graph([])
    assert g.nodes == set()
    assert g.edges == []


def test_materialize_acyclic():
    e1 = DependencyEdge(from_task="t1", to_task="t2")
    g = build_graph([e1])
    m = materialize(g)
    assert len(m.edges) == 1


def test_materialize_breaks_cycle():
    e1 = DependencyEdge(from_task="t1", to_task="t2")
    e2 = DependencyEdge(from_task="t2", to_task="t1")
    g = build_graph([e1, e2])
    m = materialize(g)
    assert len(m.edges) == 1  # one edge removed


def test_materialize_deterministic():
    e1 = DependencyEdge(from_task="t1", to_task="t2")
    e2 = DependencyEdge(from_task="t2", to_task="t1")
    g = build_graph([e1, e2])
    m1 = materialize(g)
    m2 = materialize(g)
    assert {e.id for e in m1.edges} == {e.id for e in m2.edges}
