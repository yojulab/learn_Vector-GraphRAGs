"""Ch.10 시각화: PyVis 인터랙티브 LPG 지식그래프 (안정화 후 자동 정지 + 제어 버튼)."""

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
    net.set_options("""
    {
      "physics": {
        "enabled": true,
        "barnesHut": {
          "gravitationalConstant": -4500,
          "centralGravity": 0.25,
          "springLength": 170,
          "springConstant": 0.04,
          "damping": 0.45,
          "avoidOverlap": 0.6
        },
        "stabilization": {
          "enabled": true,
          "iterations": 250,
          "updateInterval": 25,
          "fit": true
        }
      },
      "interaction": {
        "hover": true,
        "navigationButtons": true
      }
    }
    """)

    for n in nodes:
        color = "#38bdf8" if n.get("label") == "인간" else "#f87171"
        net.add_node(
            n["id"],
            label=n.get("name", n["id"]),
            title=f"{n.get('label')}: {n.get('name')}",
            color=color,
        )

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

    # 안정화 완료 후 물리 엔진 자동 정지 + 수동 일시정지/재개/화면맞춤 UI 삽입
    html_text = out_path.read_text(encoding="utf-8")
    control_snippet = """
<div id="physics-controls" style="position:fixed;top:14px;right:14px;z-index:9999;background:#1e293b;border:1px solid #475569;border-radius:8px;padding:8px 12px;color:#e2e8f0;font-family:sans-serif;font-size:13px;display:flex;gap:8px;align-items:center;">
  <span id="physics-status">안정화 계산 중...</span>
  <button id="toggle-physics" onclick="togglePhysics()" style="background:#38bdf8;color:#0f172a;border:none;border-radius:5px;padding:4px 10px;cursor:pointer;font-weight:700;">물리 재개</button>
  <button onclick="network.fit()" style="background:#334155;color:#e2e8f0;border:none;border-radius:5px;padding:4px 10px;cursor:pointer;">화면 맞춤</button>
</div>
<script>
  var physicsRunning = false;
  function updatePhysicsUI() {
    document.getElementById("physics-status").innerText = physicsRunning ? "물리 시뮬레이션 활성" : "레이아웃 고정됨 (정지)";
    document.getElementById("toggle-physics").innerText = physicsRunning ? "정지(고정)" : "물리 재개";
  }
  function togglePhysics() {
    physicsRunning = !physicsRunning;
    network.setOptions({ physics: { enabled: physicsRunning } });
    updatePhysicsUI();
  }
  if (typeof network !== "undefined") {
    network.once("stabilizationIterationsDone", function () {
      physicsRunning = false;
      network.setOptions({ physics: { enabled: false } });
      network.fit();
      updatePhysicsUI();
    });
  }
</script>
</body>"""
    html_text = html_text.replace("</body>", control_snippet)
    out_path.write_text(html_text, encoding="utf-8")

    visualizer.render_cli_table(
        "Ch.10 LPG Knowledge Graph Summary",
        ["Metric", "Count"],
        [["Nodes", len(nodes)], ["Total Relationships", len(rels)], ["Unique Edge Triples", len(seen_edges)], ["Physics", "Auto-freeze on stabilized"]],
    )
    visualizer.render_cli_panel("HTML Saved", str(out_path))
    return out_path


if __name__ == "__main__":
    main()
