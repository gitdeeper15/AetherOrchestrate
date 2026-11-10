"""Experiment 1 — Decomposition Accuracy.

Measures: how many tasks the trivial decomposition produces vs. a
hypothetical non-trivial decomposition, and whether the resulting
decomposition is always acyclic.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from aetherorchestrate.models import Goal
from aetherorchestrate.decomposition import decompose


def run() -> dict:
    goals = [
        Goal(description=f"goal-{i}", authority="alice") for i in range(10)
    ]
    results = []
    for g in goals:
        r = decompose(g)
        results.append({
            "goal": g.id,
            "task_count": len(r.decomposition.tasks),
            "acyclic": r.decomposition.is_acyclic(),
            "valid": r.valid,
        })

    return {
        "experiment": "decomposition_accuracy",
        "metric": "M1 — Decomposition accuracy",
        "goals_tested": len(goals),
        "results": results,
        "summary": {
            "mean_task_count": sum(r["task_count"] for r in results) / len(results),
            "all_acyclic": all(r["acyclic"] for r in results),
            "all_valid": all(r["valid"] for r in results),
        },
    }


if __name__ == "__main__":
    out = run()
    out_path = Path(__file__).parent / "results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"✅ {out_path}")
    print(f"  goals tested: {out['goals_tested']}")
    print(f"  mean task count: {out['summary']['mean_task_count']:.2f}")
    print(f"  all acyclic: {out['summary']['all_acyclic']}")
    print(f"  all valid: {out['summary']['all_valid']}")
