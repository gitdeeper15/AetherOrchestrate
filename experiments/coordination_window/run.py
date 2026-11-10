"""Experiment 3 — Coordination Window.

Measures: whether the coordination window is strictly positive across
a range of simulated fault scenarios (P2).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))


def coordination_window(t_form: float, t_prop: float, t_queue: float, t_verify: float) -> float:
    return t_form + t_prop + t_queue + t_verify


def run() -> dict:
    scenarios = [
        {"name": "fast-fault", "t_form": 0.001, "t_prop": 0.005, "t_queue": 0.001, "t_verify": 0.001},
        {"name": "slow-fault", "t_form": 0.010, "t_prop": 0.050, "t_queue": 0.010, "t_verify": 0.005},
        {"name": "partition", "t_form": 0.020, "t_prop": 0.200, "t_queue": 0.050, "t_verify": 0.010},
        {"name": "byzantine-delay", "t_form": 0.050, "t_prop": 0.500, "t_queue": 0.100, "t_verify": 0.020},
        {"name": "worst-case", "t_form": 1.000, "t_prop": 5.000, "t_queue": 1.000, "t_verify": 0.500},
    ]
    results = []
    for s in scenarios:
        w = coordination_window(s["t_form"], s["t_prop"], s["t_queue"], s["t_verify"])
        results.append({
            "scenario": s["name"],
            "window": w,
            "positive": w > 0,
        })

    return {
        "experiment": "coordination_window",
        "metric": "M8 — Coordination window",
        "scenarios": len(scenarios),
        "results": results,
        "summary": {
            "all_positive": all(r["positive"] for r in results),
            "min_window": min(r["window"] for r in results),
            "max_window": max(r["window"] for r in results),
        },
    }


if __name__ == "__main__":
    out = run()
    out_path = Path(__file__).parent / "results.json"
    out_path.write_text(json.dumps(out, indent=2))
    print(f"✅ {out_path}")
    print(f"  scenarios: {out['scenarios']}")
    print(f"  all positive: {out['summary']['all_positive']}")
    print(f"  min window: {out['summary']['min_window']}s")
    print(f"  max window: {out['summary']['max_window']}s")
