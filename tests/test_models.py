"""Tests for models (E1–E7)."""

import pytest
from datetime import datetime, timedelta
from aetherorchestrate.models import (
    Goal, Task, Decomposition, DependencyEdge, Claim, Completion,
    CapabilityRecord, DependencyType,
)


def test_goal_id_deterministic():
    g1 = Goal(description="test", authority="alice")
    g2 = Goal(description="test", authority="alice")
    assert g1.id == g2.id


def test_task_id_deterministic():
    t1 = Task(goal_id="g1", requires=frozenset({"cap1"}))
    t2 = Task(goal_id="g1", requires=frozenset({"cap1"}))
    assert t1.id == t2.id


def test_decomposition_acyclic():
    t1 = Task(goal_id="g", requires=frozenset(), label="t1")
    t2 = Task(goal_id="g", requires=frozenset(), label="t2")
    d = Decomposition(goal_id="g", tasks=[t1, t2], edges=[(t1.id, t2.id)])
    assert d.is_acyclic()


def test_decomposition_cyclic():
    t1 = Task(goal_id="g", requires=frozenset(), label="t1")
    t2 = Task(goal_id="g", requires=frozenset(), label="t2")
    d = Decomposition(goal_id="g", tasks=[t1, t2], edges=[(t1.id, t2.id), (t2.id, t1.id)])
    assert not d.is_acyclic()


def test_claim_active():
    c = Claim(task_id="t", agent="a", lease_until=datetime.utcnow() + timedelta(seconds=60))
    assert c.is_active()


def test_claim_expired():
    c = Claim(task_id="t", agent="a", lease_until=datetime.utcnow() - timedelta(seconds=60))
    assert not c.is_active()


def test_completion_deterministic():
    c1 = Completion(task_id="t", agent="a", result_hash="h")
    c2 = Completion(task_id="t", agent="a", result_hash="h")
    assert c1.id == c2.id


def test_capability_deterministic():
    r1 = CapabilityRecord(agent="a", capability="write", authority="alice")
    r2 = CapabilityRecord(agent="a", capability="write", authority="alice")
    assert r1.id == r2.id
