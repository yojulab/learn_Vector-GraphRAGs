"""Ch.11 시각화: Track A Neo4j Text2Cypher & 서브그래프 통계."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import plotly.graph_objects as go

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    stats = json.loads((config.PROCESSED_DATAS_DIR / "statistics_v3.json").read_text(encoding="utf-8"))
    rel_counts = stats.get("relationship_type_count", {})
    top_rels = sorted(rel_counts.items(), key=lambda x: x[1], reverse=True)[:10]

    visualizer.render_cli_table("Ch.11 Neo4j Top-10 Relationship Types", ["Type", "Count"], top_rels)
    fig = go.Figure(go.Bar(x=[k for k, _ in top_rels], y=[v for _, v in top_rels], marker_color="#38bdf8"))
    fig.update_layout(title="Ch.11 Track A (Neo4j) 관계 타입별 분포 Top-10", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch11_neo4j_subgraph.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
