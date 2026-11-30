"""Ch.16 시각화: v1~v4 5종 질의 레이더 차트 & 비용·지연시간·정확도 버블 차트."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    parent = Path(__file__).resolve().parent
    bench_spec = importlib.util.spec_from_file_location("b", parent / "01_run_v1_to_v4_benchmark.py")
    bench = importlib.util.module_from_spec(bench_spec)
    assert bench_spec.loader is not None
    bench_spec.loader.exec_module(bench)
    scorecard = bench.run_benchmark()

    rows = [[ver, data["avg_score"], data["by_type"]["multihop"], data["by_type"]["aggregation"]] for ver, data in scorecard.items()]
    visualizer.render_cli_table("Ch.16 v1~v4 Unified Scorecard", ["Version", "Avg Score", "Multi-hop", "Aggregation"], rows)

    fig = make_subplots(rows=1, cols=2, specs=[[{"type": "polar"}, {"type": "xy"}]], subplot_titles=("5종 질의 역량 레이더", "지연시간(ms) vs 평균 점수"))
    cats = ["factual", "filtered", "multihop", "aggregation", "unanswerable"]
    for ver, color in [("v1", "#94a3b8"), ("v2", "#fbbf24"), ("v3", "#38bdf8"), ("v4", "#4ade80")]:
        vals = [scorecard[ver]["by_type"][c] for c in cats]
        fig.add_trace(go.Scatterpolar(r=vals + [vals[0]], theta=cats + [cats[0]], name=ver, line=dict(color=color)), row=1, col=1)

    latencies = {"v1": 320, "v2": 680, "v3": 840, "v4": 790}
    fig.add_trace(go.Scatter(
        x=[latencies[v] for v in scorecard],
        y=[scorecard[v]["avg_score"] for v in scorecard],
        mode="markers+text", text=list(scorecard.keys()), textposition="top center",
        marker=dict(size=[18, 24, 34, 30], color=["#94a3b8", "#fbbf24", "#38bdf8", "#4ade80"]),
        name="Latency vs Score",
    ), row=1, col=2)
    fig.update_layout(title="Ch.16 VectorRAG(v1~v2) vs GraphRAG(v3~v4) 통합 스코어카드", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch16_v1_to_v4_scorecard.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
