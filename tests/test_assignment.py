"""Tests for L2 — Assignment."""

from aetherorchestrate.models import Task, CapabilityRecord
from aetherorchestrate.assignment import assign, eligible, preferred_assignee


def test_eligible_no_capabilities():
    t = Task(goal_id="g", requires=frozenset())
    assert eligible(t, ["a", "b"], []) == ["a", "b"]


def test_eligible_requires_capability():
    t = Task(goal_id="g", requires=frozenset({"write"}))
    caps = [CapabilityRecord(agent="a", capability="write", authority="root")]
    assert eligible(t, ["a", "b"], caps) == ["a"]


def test_eligible_excludes_revoked():
    t = Task(goal_id="g", requires=frozenset())
    assert eligible(t, ["a", "b"], [], revoked={"a"}) == ["b"]


def test_preferred_assignee_deterministic():
    t = Task(goal_id="g", requires=frozenset())
    caps = []
    a1 = preferred_assignee(t, ["a", "b"], caps)
    a2 = preferred_assignee(t, ["a", "b"], caps)
    assert a1 == a2


def test_assign_no_eligible():
    t = Task(goal_id="g", requires=frozenset({"write"}))
    result = assign(t, ["a"], [])
    assert not result.valid


def test_assign_with_eligible():
    t = Task(goal_id="g", requires=frozenset())
    result = assign(t, ["a", "b"], [])
    assert result.valid
    assert result.claim.agent in ["a", "b"]
