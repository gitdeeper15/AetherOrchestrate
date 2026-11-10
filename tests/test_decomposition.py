"""Tests for L1 — Decomposition."""

from aetherorchestrate.models import Goal
from aetherorchestrate.decomposition import decompose


def test_decompose_empty_goal():
    g = Goal(description="", authority="alice")
    result = decompose(g)
    assert len(result.decomposition.tasks) == 1
    assert result.valid


def test_decompose_produces_valid():
    g = Goal(description="build X", authority="alice")
    result = decompose(g)
    assert result.decomposition.is_acyclic()


def test_decompose_deterministic():
    g = Goal(description="build X", authority="alice")
    r1 = decompose(g)
    r2 = decompose(g)
    assert r1.decomposition.id == r2.decomposition.id
