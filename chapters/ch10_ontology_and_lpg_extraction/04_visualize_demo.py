"""Ch.10 시각화: Master-Slave 인터랙티브 LPG 지식그래프 (검색창 + 예제 문장 3개 + 실시간 Cypher 쿼리 연동)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    kg = json.loads((config.PROCESSED_DATAS_DIR / "lpg_knowledge_graph.json").read_text(encoding="utf-8"))
    nodes = kg.get("nodes", [])
    rels = kg.get("relationships", [])

    id_to_node = {n["id"]: n for n in nodes}
    unique_edges = []
    seen = set()
    for idx, r in enumerate(rels):
        s = r.get("start_node_id") or r.get("start_id")
        e = r.get("end_node_id") or r.get("end_id")
        t = r.get("type", "REL")
        key = (s, e, t)
        if s in id_to_node and e in id_to_node and key not in seen:
            seen.add(key)
            unique_edges.append(
                {
                    "id": f"E{idx}",
                    "from": s,
                    "to": e,
                    "type": t,
                    "from_name": id_to_node[s].get("name", s),
                    "to_name": id_to_node[e].get("name", e),
                    "episode": str(r.get("properties", {}).get("episode_number", "")),
                }
            )

    vis_nodes = [
        {
            "id": n["id"],
            "label": n.get("name", n["id"]),
            "group": n.get("label", "인간"),
            "title": f"{n.get('label', '인간')}: {n.get('name', n['id'])} ({n['id']})",
        }
        for n in nodes
    ]

    nodes_json = json.dumps(vis_nodes, ensure_ascii=False)
    edges_json = json.dumps(unique_edges, ensure_ascii=False)

    out_path = visualizer.ensure_viz_dir() / "ch10_lpg_graph.html"
    html_doc = f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Ch.10 Master-Slave 인터랙티브 LPG 지식그래프 &amp; Cypher 탐색기</title>
  <script src="https://unpkg.com/vis-network/standalone/umd/vis-network.min.js"></script>
  <style>
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0;
      padding: 0;
      width: 100%;
      height: 100%;
      background: #0b1120;
      color: #e2e8f0;
      font-family: "Pretendard", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      overflow: hidden;
    }}
    .layout {{
      display: grid;
      grid-template-columns: minmax(0, 1.55fr) minmax(340px, 0.95fr);
      width: 100%;
      height: 100%;
    }}
    .master {{
      position: relative;
      height: 100%;
      background: #0f172a;
      border-right: 1px solid #26344f;
    }}
    #kg-canvas {{
      width: 100%;
      height: 100%;
    }}
    .master-bar {{
      position: absolute;
      top: 12px;
      left: 12px;
      right: 12px;
      z-index: 20;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      pointer-events: none;
    }}
    .master-pill, .ctrl-group {{
      pointer-events: auto;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(15, 23, 42, 0.90);
      border: 1px solid #334155;
      border-radius: 10px;
      padding: 6px 10px;
      font-size: 12.5px;
      backdrop-filter: blur(6px);
    }}
    .dot-h {{ width: 10px; height: 10px; border-radius: 50%; background: #38bdf8; display: inline-block; }}
    .dot-d {{ width: 10px; height: 10px; border-radius: 50%; background: #f87171; display: inline-block; }}
    .ctrl-btn {{
      background: #1e293b;
      color: #e2e8f0;
      border: 1px solid #475569;
      border-radius: 6px;
      padding: 4px 9px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
    }}
    .ctrl-btn:hover {{ background: #38bdf8; color: #0f172a; border-color: #38bdf8; }}
    .ctrl-btn.primary {{ background: #0284c7; border-color: #38bdf8; color: #fff; }}

    .slave {{
      height: 100%;
      overflow-y: auto;
      padding: 16px;
      background: #0b1120;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .panel {{
      background: #131c31;
      border: 1px solid #26344f;
      border-radius: 12px;
      padding: 12px 14px;
    }}
    .panel-title {{
      font-size: 13px;
      font-weight: 800;
      color: #7dd3fc;
      text-transform: uppercase;
      letter-spacing: 0.03em;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .search-row {{
      display: flex;
      gap: 6px;
    }}
    .search-input {{
      flex: 1;
      min-width: 0;
      background: #020617;
      color: #f8fafc;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 8px 10px;
      font-size: 13px;
    }}
    .search-input:focus {{ outline: 2px solid #38bdf8; border-color: #38bdf8; }}
    .preset-list {{
      display: flex;
      flex-direction: column;
      gap: 7px;
    }}
    .preset-btn {{
      text-align: left;
      background: #1e293b;
      color: #e2e8f0;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 9px 11px;
      font-size: 12.5px;
      line-height: 1.4;
      cursor: pointer;
      transition: background .15s, border-color .15s;
    }}
    .preset-btn:hover, .preset-btn.active {{
      background: rgba(14, 165, 233, 0.18);
      border-color: #38bdf8;
      color: #fff;
    }}
    .preset-btn b {{ color: #38bdf8; display: block; margin-bottom: 2px; font-size: 12px; }}
    .cypher-box {{
      margin: 0;
      background: #020617;
      border: 1px solid #1e293b;
      border-radius: 8px;
      padding: 10px 12px;
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12px;
      line-height: 1.5;
      color: #86efac;
      white-space: pre-wrap;
      word-break: break-word;
    }}
    .stats-row {{
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 8px;
    }}
    .stat-badge {{
      background: rgba(56, 189, 248, 0.14);
      color: #bae6fd;
      border: 1px solid rgba(56, 189, 248, 0.35);
      border-radius: 999px;
      padding: 2px 9px;
      font-size: 12px;
      font-weight: 700;
    }}
    .result-list {{
      max-height: 230px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 5px;
    }}
    .triple-item {{
      background: #0f172a;
      border: 1px solid #1e293b;
      border-radius: 7px;
      padding: 6px 9px;
      font-size: 12px;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
      cursor: pointer;
    }}
    .triple-item:hover {{ border-color: #38bdf8; }}
    .rel-chip {{
      font-family: "JetBrains Mono", monospace;
      font-size: 11px;
      font-weight: 700;
      padding: 1px 6px;
      border-radius: 4px;
      background: rgba(245, 165, 36, 0.18);
      color: #fbbf24;
    }}
    @media (max-width: 820px) {{
      .layout {{ grid-template-columns: 1fr; grid-template-rows: 52% 48%; }}
      .master {{ border-right: none; border-bottom: 1px solid #26344f; }}
    }}
  </style>
</head>
<body>
  <div class="layout">
    <!-- MASTER: Interactive LPG Graph -->
    <section class="master" aria-label="Master 지식그래프 캔버스">
      <div class="master-bar">
        <div class="master-pill">
          <span class="dot-h"></span> 인간 (13)
          <span class="dot-d" style="margin-left:6px"></span> 혈귀 (6)
          <span style="color:#94a3b8;margin-left:6px">| 노드 클릭 시 1-Hop 탐색</span>
        </div>
        <div class="ctrl-group">
          <span id="physics-status" style="color:#94a3b8">안정화 계산 중...</span>
          <button id="toggle-physics" class="ctrl-btn primary" type="button" onclick="togglePhysics()">물리 재개</button>
          <button class="ctrl-btn" type="button" onclick="network.fit({{animation:true}})">화면 맞춤</button>
          <button class="ctrl-btn" type="button" onclick="resetGraph()">전체 초기화</button>
        </div>
      </div>
      <div id="kg-canvas"></div>
    </section>

    <!-- SLAVE: Search + 3 Example Queries + Live Cypher + Matched Triples -->
    <aside class="slave" aria-label="Slave 질의 및 Cypher 탐색 패널">
      <div class="panel">
        <div class="panel-title">
          <span>🔍 Slave 검색 &amp; 질의 입력</span>
          <span style="color:#94a3b8;font-weight:600;font-size:11px">인물 · 혈귀 · 관계명</span>
        </div>
        <div class="search-row">
          <input id="kg-search" class="search-input" type="text" placeholder="예: 탄지로, 루이, 혈귀, PROTECTS, TRAINS..." />
          <button class="ctrl-btn primary" type="button" onclick="runFreeSearch()">실행</button>
          <button class="ctrl-btn" type="button" onclick="resetGraph()">초기화</button>
        </div>
      </div>

      <div class="panel">
        <div class="panel-title"><span>✨ 예제 문장 (클릭 시 그래프 + Cypher 동시 반영)</span></div>
        <div class="preset-list">
          <button class="preset-btn" id="preset-1" type="button" onclick="runPreset(1)">
            <b>예제 1 · 인물 중심 협력/보호 탐색</b>
            “카마도 탄지로가 보호(PROTECTS)하거나 구조·협력한 인물들은?”
          </button>
          <button class="preset-btn" id="preset-2" type="button" onclick="runPreset(2)">
            <b>예제 2 · 라벨 필터 + 적대 관계 탐색</b>
            “모든 혈귀(6명)와 연결된 전투·적대(ATTACKS / ENEMY_OF / DEFEATS) 관계는?”
          </button>
          <button class="preset-btn" id="preset-3" type="button" onclick="runPreset(3)">
            <b>예제 3 · 관계 타입 중심 수련 네트워크</b>
            “훈련(TRAINS / TRAINS_WITH / TEACHES)으로 이어진 사제·수련 관계도는?”
          </button>
        </div>
      </div>

      <div class="panel">
        <div class="panel-title">
          <span>⚡ 실행된 Cypher Query</span>
          <button class="ctrl-btn" type="button" onclick="copyCypher(this)">복사</button>
        </div>
        <pre id="cypher-code" class="cypher-box">MATCH (a)-[r]-&gt;(b)
RETURN a.name, type(r), b.name
LIMIT 50;</pre>
      </div>

      <div class="panel" style="flex:1">
        <div class="panel-title"><span>📊 매칭 결과 (클릭 시 해당 관계 포커스)</span></div>
        <div class="stats-row">
          <span class="stat-badge" id="stat-nodes">노드 19 / 19</span>
          <span class="stat-badge" id="stat-edges">간선 {len(unique_edges)} / {len(unique_edges)}</span>
          <span class="stat-badge" id="stat-mode">전체 보기</span>
        </div>
        <div id="result-list" class="result-list"></div>
      </div>
    </aside>
  </div>

  <script>
    const RAW_NODES = {nodes_json};
    const RAW_EDGES = {edges_json};

    function baseNodeStyle(n, active = true) {{
      const isHuman = n.group === '인간';
      if (!active) {{
        return {{
          id: n.id,
          label: n.label,
          title: n.title,
          color: {{ background: '#1e293b', border: '#334155' }},
          font: {{ color: '#475569', size: 12 }},
          size: 14,
        }};
      }}
      return {{
        id: n.id,
        label: n.label,
        title: n.title,
        color: isHuman
          ? {{ background: '#38bdf8', border: '#bae6fd', highlight: {{ background: '#7dd3fc', border: '#ffffff' }} }}
          : {{ background: '#f87171', border: '#fecaca', highlight: {{ background: '#fca5a5', border: '#ffffff' }} }},
        font: {{ color: '#f8fafc', size: 14, strokeWidth: 2, strokeColor: '#0f172a' }},
        size: 20,
      }};
    }}

    function baseEdgeStyle(e, active = true) {{
      if (!active) {{
        return {{
          id: e.id,
          from: e.from,
          to: e.to,
          label: '',
          arrows: 'to',
          color: {{ color: 'rgba(71, 85, 105, 0.14)' }},
          width: 1,
        }};
      }}
      return {{
        id: e.id,
        from: e.from,
        to: e.to,
        label: e.type,
        title: e.from_name + ' -[' + e.type + ']-> ' + e.to_name + (e.episode ? ' (Ep.' + e.episode + ')' : ''),
        arrows: 'to',
        color: {{ color: '#64748b', highlight: '#fbbf24' }},
        font: {{ color: '#cbd5e1', size: 10, align: 'middle', strokeWidth: 2, strokeColor: '#0f172a' }},
        width: 1.6,
      }};
    }}

    const nodesDS = new vis.DataSet(RAW_NODES.map(n => baseNodeStyle(n, true)));
    const edgesDS = new vis.DataSet(RAW_EDGES.map(e => baseEdgeStyle(e, true)));

    const network = new vis.Network(
      document.getElementById('kg-canvas'),
      {{ nodes: nodesDS, edges: edgesDS }},
      {{
        physics: {{
          enabled: true,
          barnesHut: {{
            gravitationalConstant: -5200,
            centralGravity: 0.25,
            springLength: 175,
            springConstant: 0.04,
            damping: 0.45,
            avoidOverlap: 0.65,
          }},
          stabilization: {{ enabled: true, iterations: 220, updateInterval: 25, fit: true }},
        }},
        interaction: {{ hover: true, tooltipDelay: 120, navigationButtons: true }},
      }}
    );

    let physicsRunning = false;
    function updatePhysicsUI() {{
      document.getElementById('physics-status').textContent = physicsRunning ? '물리 활성' : '레이아웃 고정';
      document.getElementById('toggle-physics').textContent = physicsRunning ? '정지(고정)' : '물리 재개';
    }}
    function togglePhysics() {{
      physicsRunning = !physicsRunning;
      network.setOptions({{ physics: {{ enabled: physicsRunning }} }});
      updatePhysicsUI();
    }}
    network.once('stabilizationIterationsDone', () => {{
      physicsRunning = false;
      network.setOptions({{ physics: {{ enabled: false }} }});
      network.fit();
      updatePhysicsUI();
    }});

    function clearPresetActive() {{
      [1, 2, 3].forEach(i => document.getElementById('preset-' + i).classList.remove('active'));
    }}

    function applyFilter(matchedNodeIds, matchedEdges, cypherText, modeLabel) {{
      const nodeSet = new Set(matchedNodeIds);
      const edgeSet = new Set(matchedEdges.map(e => e.id));

      nodesDS.update(RAW_NODES.map(n => {{
        const on = nodeSet.has(n.id);
        const st = baseNodeStyle(n, on);
        if (on && nodeSet.size < RAW_NODES.length) {{
          st.size = 24;
        }}
        return st;
      }}));
      edgesDS.update(RAW_EDGES.map(e => {{
        const on = edgeSet.has(e.id);
        const st = baseEdgeStyle(e, on);
        if (on && edgeSet.size < RAW_EDGES.length) {{
          st.color = {{ color: '#fbbf24', highlight: '#38bdf8' }};
          st.width = 2.6;
        }}
        return st;
      }}));

      document.getElementById('cypher-code').textContent = cypherText;
      document.getElementById('stat-nodes').textContent = `노드 ${{nodeSet.size}} / ${{RAW_NODES.length}}`;
      document.getElementById('stat-edges').textContent = `간선 ${{matchedEdges.length}} / ${{RAW_EDGES.length}}`;
      document.getElementById('stat-mode').textContent = modeLabel;

      const listEl = document.getElementById('result-list');
      if (!matchedEdges.length) {{
        listEl.innerHTML = '<div style="color:#94a3b8;font-size:12.5px;padding:6px">일치하는 관계가 없습니다. 다른 키워드나 예제 버튼을 선택해 보세요.</div>';
      }} else {{
        listEl.innerHTML = matchedEdges.slice(0, 40).map(e =>
          `<div class="triple-item" onclick="focusPair('${{e.from}}','${{e.to}}')">
             <b>${{e.from_name}}</b>
             <span class="rel-chip">${{e.type}}</span>
             <b>${{e.to_name}}</b>
           </div>`
        ).join('');
      }}

      if (nodeSet.size > 0 && nodeSet.size < RAW_NODES.length) {{
        network.fit({{ nodes: Array.from(nodeSet), animation: {{ duration: 450 }} }});
      }} else {{
        network.fit({{ animation: {{ duration: 450 }} }});
      }}
    }}

    function focusPair(id1, id2) {{
      network.fit({{ nodes: [id1, id2], animation: {{ duration: 350 }} }});
      network.selectNodes([id1, id2]);
    }}

    function runPreset(num) {{
      clearPresetActive();
      document.getElementById('preset-' + num).classList.add('active');

      if (num === 1) {{
        document.getElementById('kg-search').value = '카마도 탄지로 PROTECTS ALLY_OF RESCUES';
        const target = RAW_NODES.find(n => n.label.includes('탄지로'));
        const relTypes = new Set(['PROTECTS', 'ALLY_OF', 'RESCUES']);
        const edges = RAW_EDGES.filter(e => (e.from === target.id || e.to === target.id) && relTypes.has(e.type));
        const nids = new Set([target.id]);
        edges.forEach(e => {{ nids.add(e.from); nids.add(e.to); }});
        applyFilter(
          nids,
          edges,
          `MATCH (a:인간 {{name: '카마도 탄지로'}})-[r:PROTECTS|ALLY_OF|RESCUES]-(b)\nRETURN a.name AS source, type(r) AS rel, b.name AS target, labels(b) AS label\nLIMIT 25;`,
          '예제 1 · 탄지로 협력/보호'
        );
      }} else if (num === 2) {{
        document.getElementById('kg-search').value = '혈귀 ATTACKS ENEMY_OF DEFEATS BATTLES';
        const demonIds = new Set(RAW_NODES.filter(n => n.group === '혈귀').map(n => n.id));
        const relTypes = new Set(['ATTACKS', 'ENEMY_OF', 'DEFEATS', 'BATTLES']);
        const edges = RAW_EDGES.filter(e => (demonIds.has(e.from) || demonIds.has(e.to)) && relTypes.has(e.type));
        const nids = new Set(demonIds);
        edges.forEach(e => {{ nids.add(e.from); nids.add(e.to); }});
        applyFilter(
          nids,
          edges,
          `MATCH (d:혈귀)-[r:ATTACKS|ENEMY_OF|DEFEATS|BATTLES]-(n)\nRETURN d.name AS demon, type(r) AS rel, n.name AS target\nLIMIT 30;`,
          '예제 2 · 혈귀 적대/전투'
        );
      }} else if (num === 3) {{
        document.getElementById('kg-search').value = 'TRAINS TRAINS_WITH TEACHES';
        const relTypes = new Set(['TRAINS', 'TRAINS_WITH', 'TEACHES']);
        const edges = RAW_EDGES.filter(e => relTypes.has(e.type));
        const nids = new Set();
        edges.forEach(e => {{ nids.add(e.from); nids.add(e.to); }});
        applyFilter(
          nids,
          edges,
          `MATCH (a)-[r:TRAINS|TRAINS_WITH|TEACHES]->(b)\nRETURN a.name AS mentor_or_peer, type(r) AS rel, b.name AS trainee\nLIMIT 25;`,
          '예제 3 · 사제/수련 네트워크'
        );
      }}
    }}

    function runFreeSearch() {{
      clearPresetActive();
      const raw = (document.getElementById('kg-search').value || '').trim();
      if (!raw) {{ resetGraph(); return; }}
      const q = raw.toLowerCase();

      // 1) 라벨 검색 (혈귀 / 인간)
      if (q === '혈귀' || q === '인간') {{
        const matchedNodes = RAW_NODES.filter(n => n.group === raw);
        const nids = new Set(matchedNodes.map(n => n.id));
        const edges = RAW_EDGES.filter(e => nids.has(e.from) || nids.has(e.to));
        edges.forEach(e => {{ nids.add(e.from); nids.add(e.to); }});
        applyFilter(
          nids,
          edges,
          `MATCH (n:${{raw}})-[r]-(m)\nRETURN n.name AS entity, type(r) AS rel, m.name AS connected\nLIMIT 30;`,
          `라벨 검색: ${{raw}}`
        );
        return;
      }}

      // 2) 관계 타입 또는 인물명 부분 일치 검색
      const matchedNodeIds = new Set(
        RAW_NODES.filter(n => n.label.toLowerCase().includes(q) || n.group.toLowerCase().includes(q)).map(n => n.id)
      );
      const matchedEdges = RAW_EDGES.filter(e =>
        e.type.toLowerCase().includes(q) || matchedNodeIds.has(e.from) || matchedNodeIds.has(e.to)
      );
      const finalNodes = new Set(matchedNodeIds);
      matchedEdges.forEach(e => {{ finalNodes.add(e.from); finalNodes.add(e.to); }});

      const isRelOnly = matchedNodeIds.size === 0 && matchedEdges.length > 0;
      const cypher = isRelOnly
        ? `MATCH (a)-[r]->(b)\nWHERE toUpper(type(r)) CONTAINS '${{raw.toUpperCase()}}'\nRETURN a.name, type(r), b.name\nLIMIT 30;`
        : `MATCH (a)-[r]-(b)\nWHERE a.name CONTAINS '${{raw}}' OR toUpper(type(r)) CONTAINS '${{raw.toUpperCase()}}'\nRETURN a.name, type(r), b.name\nLIMIT 30;`;
      applyFilter(finalNodes, matchedEdges, cypher, `검색: "${{raw}}"`);
    }}

    function resetGraph() {{
      clearPresetActive();
      document.getElementById('kg-search').value = '';
      applyFilter(
        RAW_NODES.map(n => n.id),
        RAW_EDGES,
        `MATCH (a)-[r]->(b)\nRETURN a.name AS source, type(r) AS rel, b.name AS target\nLIMIT 50;`,
        '전체 보기'
      );
    }}

    network.on('click', (params) => {{
      if (params.nodes && params.nodes.length === 1) {{
        clearPresetActive();
        const nid = params.nodes[0];
        const node = RAW_NODES.find(n => n.id === nid);
        const edges = RAW_EDGES.filter(e => e.from === nid || e.to === nid);
        const nids = new Set([nid]);
        edges.forEach(e => {{ nids.add(e.from); nids.add(e.to); }});
        document.getElementById('kg-search').value = node.label;
        applyFilter(
          nids,
          edges,
          `MATCH (a:${{node.group}} {{name: '${{node.label}}'}})-[r]-(b)\nRETURN a.name AS selected, type(r) AS rel, b.name AS neighbor\nLIMIT 30;`,
          `노드 선택: ${{node.label}}`
        );
      }}
    }});

    document.getElementById('kg-search').addEventListener('keydown', (ev) => {{
      if (ev.key === 'Enter') runFreeSearch();
    }});

    function copyCypher(btn) {{
      const txt = document.getElementById('cypher-code').textContent;
      navigator.clipboard?.writeText(txt);
      const prev = btn.textContent;
      btn.textContent = '✓ 복사됨';
      setTimeout(() => {{ btn.textContent = prev; }}, 1200);
    }}

    // 초기 전체 결과 렌더
    resetGraph();
  </script>
</body>
</html>
"""
    out_path.write_text(html_doc, encoding="utf-8")

    visualizer.render_cli_table(
        "Ch.10 LPG Knowledge Graph Summary (Master-Slave)",
        ["Metric", "Value"],
        [
            ["Nodes", len(nodes)],
            ["Total Relationships", len(rels)],
            ["Unique Edge Triples", len(unique_edges)],
            ["Interactive UI", "Master-Slave (Search + 3 Presets + Live Cypher)"],
        ],
    )
    visualizer.render_cli_panel("HTML Saved", str(out_path))
    return out_path


if __name__ == "__main__":
    main()
