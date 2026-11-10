"""Tests for L3 — Scheduling."""

from aetherorchestrate.models import Task, DependencyEdge, DependencyType
from aetherorchestrate.scheduling import schedule


def test_schedule_empty():
    result = schedule([], [])
    assert result.feasible
    assert result.order == []


def test_schedule_linear():
    t1 = Task(goal_id="g", requires=frozenset(), label="t1")
    t2 = Task(goal_id="g", requires=frozenset(), label="t2")
    edge = DependencyEdge(from_task=t1.id, to_task=t2.id, type=DependencyType.FINISH_TO_START)
    result = schedule([t1, t2], [edge])
    assert result.feasible
    assert result.order.index(t1.id) < result.order.index(t2.id)


def test_schedule_cycle():
    t1 = Task(goal_id="g", requires=frozenset(), label="t1")
    t2 = Task(goal_id="g", requires=frozenset(), label="t2")
    e1 = DependencyEdge(from_task=t1.id, to_task=t2.id)
    e2 = DependencyEdge(from_task=t2.id, to_task=t1.id)
    result = schedule([t1, t2], [e1, e2])
    assert not result.feasible
