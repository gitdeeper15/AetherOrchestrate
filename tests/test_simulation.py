"""Tests for simulation layer."""

from aetherorchestrate.simulation import Network, Node, Testbed


def test_network_add_node():
    n = Network()
    n.add_node("a")
    assert "a" in n.nodes


def test_network_reachability():
    n = Network()
    n.add_node("a")
    n.add_node("b")
    assert n.can_reach("a", "b")


def test_network_partition():
    n = Network()
    n.add_node("a")
    n.add_node("b")
    n.partition({"a"}, {"b"})
    assert not n.can_reach("a", "b")
    assert not n.can_reach("b", "a")


def test_network_heal():
    n = Network()
    n.add_node("a")
    n.add_node("b")
    n.partition({"a"}, {"b"})
    n.heal()
    assert n.can_reach("a", "b")


def test_testbed_broadcast():
    tb = Testbed()
    tb.add_node("a")
    tb.add_node("b")
    tb.broadcast("a", "delta-1")
    assert tb.nodes["b"].has("delta-1")
    assert not tb.nodes["a"].has("delta-1")


def test_testbed_converge():
    tb = Testbed()
    tb.add_node("a")
    tb.add_node("b")
    tb.broadcast("a", "delta-1")
    tb.broadcast("b", "delta-1")
    assert tb.converge()
