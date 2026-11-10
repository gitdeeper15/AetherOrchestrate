"""Tests for invariants I1–I10."""

from aetherorchestrate.models import Goal, Task, DependencyEdge, Claim, Completion
from aetherorchestrate.decomposition import decompose
from aetherorchestrate.scheduling import schedule
from aetherorchestrate.dependencies import build_graph, materialize
from datetime import datetime, timedelta


def test_I1_task_uniqueness():
    g = Goal(description="g", authority="alice")
    result = decompose(g)
    ids = [t.id for t in result.decomposition.tasks]
    assert len(ids) == len(set(ids))


def test_I2_decomposition_acyclic():
    g = Goal(description="g", authority="alice")
    result = decompose(g)
    assert result.decomposition.is_acyclic()


def test_I3_weak_exclusivity():
    t = Task(goal_id="g", requires=frozenset())
    c1 = Claim(task_id=t.id, agent="a", lease_until=datetime.utcnow() + timedelta(seconds=60))
    c2 = Claim(task_id=t.id, agent="b", lease_until=datetime.utcnow() + timedelta(seconds=60))
    active = [c for c in [c1, c2] if c.is_active()]
    assert len(active) == 2  # weak: both can be active


def test_I4_schedule_respects_dependencies():
    t1 = Task(goal_id="g", requires=frozenset(), label="t1")
    t2 = Task(goal_id="g", requires=frozenset(), label="t2")
    edge = DependencyEdge(from_task=t1.id, to_task=t2.id)
    result = schedule([t1, t2], [edge])
    assert result.feasible
    assert result.order.index(t1.id) < result.order.index(t2.id)


def test_I6_materialization_deterministic():
    e1 = DependencyEdge(from_task="t1", to_task="t2")
    e2 = DependencyEdge(from_task="t2", to_task="t1")
    g = build_graph([e1, e2])
    m1 = materialize(g)
    m2 = materialize(g)
    assert {e.id for e in m1.edges} == {e.id for e in m2.edges}


def test_I10_monotone_state():
    from aetherorchestrate.simulation import Node
    n = Node(id="a")
    n.admit("d1")
    n.admit("d2")
    assert "d1" in n.admitted
    assert "d2" in n.admitted
