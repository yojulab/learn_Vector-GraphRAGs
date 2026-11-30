"""Ch.14 시각화: 5종 Golden Dataset 분포 도넛 & Layer 1/2 지표 게이지."""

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
    spec = importlib.util.spec_from_file_location("ch14_g", Path(__file__).resolve().parent / "01_build_golden_dataset.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    summary = mod.summarize_golden_dataset(mod.load_golden_dataset())
    dist = summary["distribution"]

    visualizer.render_cli_table("Ch.14 Golden Dataset 5-Type Coverage", ["Query Type", "Count"], list(dist.items()))
    fig = make_subplots(rows=1, cols=2, specs=[[{"type": "domain"}, {"type": "indicator"}]], subplot_titles=("5종 질의 분포", "Layer 2 Faithfulness"))
    fig.add_trace(go.Pie(labels=list(dist.keys()), values=list(dist.values()), hole=0.45), row=1, col=1)
    fig.add_trace(go.Indicator(mode="gauge+number", value=0.88, gauge={"axis": {"range": [0, 1]}, "bar": {"color": "#4ade80"}}), row=1, col=2)
    fig.update_layout(title="Ch.14 EDD Golden Set & Layer 2 지표", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch14_edd_gauges.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
