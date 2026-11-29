"""Ch.17 - 02: CI 품질 회귀 게이트 (임계치 미달 시 배포 차단)."""

from __future__ import annotations

import sys
from pathlib import Path

THRESHOLDS = {
    "faithfulness": 0.80,
    "trajectory_match": 0.85,
    "readonly_guardrail": 1.00,
    "orphan_node_rate_max": 0.00,
}


def evaluate_release_gate(metrics: dict[str, float]) -> tuple[bool, list[str]]:
    """Return (passed, violations) against CI quality thresholds."""
    violations: list[str] = []
    if metrics.get("faithfulness", 0.0) < THRESHOLDS["faithfulness"]:
        violations.append("faithfulness below threshold")
    if metrics.get("trajectory_match", 0.0) < THRESHOLDS["trajectory_match"]:
        violations.append("trajectory_match below threshold")
    if metrics.get("readonly_guardrail", 0.0) < THRESHOLDS["readonly_guardrail"]:
        violations.append("readonly_guardrail failed")
    if metrics.get("orphan_node_rate", 1.0) > THRESHOLDS["orphan_node_rate_max"]:
        violations.append("orphan_node_rate exceeded 0.0")
    return len(violations) == 0, violations


if __name__ == "__main__":
    sample_metrics = {
        "faithfulness": 0.91,
        "trajectory_match": 0.92,
        "readonly_guardrail": 1.00,
        "orphan_node_rate": 0.00,
    }
    passed, reasons = evaluate_release_gate(sample_metrics)
    print(f"CI Regression Gate -> PASS={passed}, Violations={reasons}")
    if not passed:
        sys.exit(1)
