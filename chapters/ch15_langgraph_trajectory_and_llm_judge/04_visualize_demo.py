"""Ch.15 시각화: 가드레일 차단 로그 & Position-Swap Pairwise Judge 2x2 히트맵."""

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
    spec = importlib.util.spec_from_file_location("ch15_g", Path(__file__).resolve().parent / "01_deterministic_guardrails.py")
    gmod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(gmod)

    alerts = [
        ["MATCH (n:인간) RETURN n.name LIMIT 10", str(gmod.validate_readonly_cypher("MATCH (n:인간) RETURN n.name LIMIT 10"))],
        ["MATCH (n) DETACH DELETE n", str(gmod.validate_readonly_cypher("MATCH (n) DETACH DELETE n"))],
        ["010-1234-5678 / a@b.com", gmod.mask_pii("010-1234-5678 / a@b.com")],
    ]
    visualizer.render_cli_table("Ch.15 Deterministic Guardrail Alerts", ["Input", "Result"], alerts)

    fig = go.Figure(data=go.Heatmap(
        z=[[1, 4], [0, 0]],
        x=["Swapped: v1 Win", "Swapped: v3 Win"],
        y=["Forward: v1 Win", "Forward: v3 Win"],
        colorscale="Blues",
        text=[["TIE / Bias", "Consistent v3 Win (4/5)"], ["Consistent v1 Win", "TIE / Bias"]],
        texttemplate="%{text}",
    ))
    fig.update_layout(title="Ch.15 Position-Swap Pairwise A/B Judge 일관성 매트릭스", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch15_judge_heatmap.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
