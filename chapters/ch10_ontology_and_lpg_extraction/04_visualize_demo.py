"""Ch.10 시각화: PyVis 인터랙티브 LPG 지식그래프 (19개 정점 · 310개 간선)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from pyvis.network import Network

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    kg = json.loads((config.PROCESSED_DATAS_DIR / "lpg_knowledge_graph.json").read_text(encoding="utf-8"))
    nodes = kg.get("nodes", [])
    rels = kg.get("relationships", [])

    net = Network(height="720px", width="100%", bgcolor="#0f172a", font_color="#e2e8f0", directed=True)
    for n in nodes:
        color = "#38bdf8" if n.get("label") == "인간" else "#f87171"
        net.add_node(n["id"], label=n.get("name", n["id"]), title=f"{n.get('label')}: {n.get('name')}", color=color)

    seen_edges = set()
    for r in rels:
        s = r.get("start_node_id") or r.get("start_id")
        e = r.get("end_node_id") or r.get("end_id")
        t = r.get("type", "REL")
        key = (s, e, t)
        if s and e and key not in seen_edges:
            seen_edges.add(key)
            net.add_edge(s, e, label=t, title=r.get("properties", {}).get("episode_number", ""))

    out_path = visualizer.ensure_viz_dir() / "ch10_lpg_graph.html"
    net.save_graph(str(out_path))
    visualizer.render_cli_table("Ch.10 LPG Knowledge Graph Summary", ["Metric", "Count"], [["Nodes", len(nodes)], ["Total Relationships", len(rels)], ["Unique Edge Triples", len(seen_edges)]])
    visualizer.render_cli_panel("HTML Saved", str(out_path))
    return out_path


if __name__ == "__main__":
    main()
