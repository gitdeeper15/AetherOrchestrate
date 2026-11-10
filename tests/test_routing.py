"""Tests for L5 — Routing."""

from datetime import datetime, timedelta
from aetherorchestrate.models import Task, Claim
from aetherorchestrate.routing import route


def test_route_no_claims():
    t = Task(goal_id="g", requires=frozenset())
    result = route([t], [])
    assert not result.complete
    assert result.delivered[t.id] is False


def test_route_with_claim():
    t = Task(goal_id="g", requires=frozenset())
    c = Claim(task_id=t.id, agent="a", lease_until=datetime.utcnow() + timedelta(seconds=60))
    result = route([t], [c])
    assert result.complete
    assert result.delivered[t.id] is True


def test_route_expired_claim():
    t = Task(goal_id="g", requires=frozenset())
    c = Claim(task_id=t.id, agent="a", lease_until=datetime.utcnow() - timedelta(seconds=60))
    result = route([t], [c])
    assert not result.delivered[t.id]
