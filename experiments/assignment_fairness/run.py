"""Experiment 2 — Assignment Fairness.

Measures: how evenly the hash-based preferred-assignee rule distributes
tasks across agents with identical capabilities.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from collections import Counter

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from aetherorchestrate.models import Task
from aetherorchestrate.assignment import preferred_assignee


def jain_index(loads: list[int]) -> float:
    if not loads or sum(loads) == 0:
        return 0.0
    n = len(loads)
    return (sum(loads) ** 2) / (n * sum(x ** 2 for x in loads))


def run() -> dict:
    agents = [f"agent-{i}" for i in range(10)]
    tasks = [Task(goal_id="g", requires=frozenset(), label=f"t{i}") for i in range(100)]
    assignments = []
    for t in tasks:
        a = preferred_assignee(t, agents, [])
        assignments.append(a)

    counts = Counter(assignments)
    loads = [counts.get(a, 0) for a in agents]
    fairness = jain_index(loads)

    return {
        "experiment": "assignment_fairness",
        "metric": "M4 — Assignment fairness (Jain index)",
        "agents": len(agents),
        "tasks": len(tasks),
        "loads": dict(counts),
        "jain_index": fairness,
        "expected_formula": len(tasks) / (len(tasks) + len(agents) - 1),
    }


if __name__ == "__main__":
    out = run()
    out_path = Path(__file__).parent / "results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"✅ {out_path}")
    print(f"  agents: {out['agents']}, tasks: {out['tasks']}")
    print(f"  Jain index: {out['jain_index']:.4f}")
    print(f"  expected formula: {out['expected_formula']:.4f}")
    print(f"  loads: {out['loads']}")
