"""Ch.17 시각화: CI 품질 회귀 게이트 PASS/FAIL 배지 & Span 지연시간 워터폴."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import plotly.graph_objects as go

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    spec = importlib.util.spec_from_file_location("gate", Path(__file__).resolve().parent / "02_ci_regression_gate.py")
    gmod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(gmod)

    metrics = {"faithfulness": 0.91, "trajectory_match": 0.92, "readonly_guardrail": 1.00, "orphan_node_rate": 0.00}
    passed, reasons = gmod.evaluate_release_gate(metrics)
    visualizer.render_cli_panel("Ch.17 CI Regression Gate", f"PASS={passed} | Violations={reasons} | Metrics={metrics}", style="green" if passed else "red")

    spans = [("classify_route", 35), ("vector_search", 140), ("cypher_exec", 190), ("llm_synthesis", 420)]
    fig = go.Figure(go.Bar(x=[s[1] for s in spans], y=[s[0] for s in spans], orientation="h", marker_color="#38bdf8"))
    fig.update_layout(title=f"Ch.17 Trace Span 지연시간 워터폴 (CI Gate: {'PASS' if passed else 'FAIL'})", xaxis_title="Latency (ms)", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch17_ci_gate_waterfall.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
