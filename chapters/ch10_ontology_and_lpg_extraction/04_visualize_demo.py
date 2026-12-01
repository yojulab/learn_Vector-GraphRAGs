"""Ch.10 시각화: Master-Slave 인터랙티브 LPG 지식그래프 (DEMO Not DB · 한글 Rule-Based 검색 + 즉시 서브그래프 필터링)."""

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
  <title>Ch.10 Master-Slave 인터랙티브 LPG 지식그래프 (DEMO · Rule-Based)</title>
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/dist/vis-network.min.css" />
  <script src="https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/vis-network.min.js"></script>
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
      grid-template-columns: minmax(0, 1.55fr) minmax(350px, 0.95fr);
      width: 100vw;
      height: 100vh;
    }}
    .master {{
      position: relative;
      width: 100%;
      height: 100%;
      min-height: 460px;
      background: #0f172a;
      border-right: 1px solid #26344f;
      overflow: hidden;
    }}
    #kg-canvas {{
      position: absolute;
      inset: 0;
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
      background: rgba(15, 23, 42, 0.92);
      border: 1px solid #334155;
      border-radius: 10px;
      padding: 6px 10px;
      font-size: 12.5px;
      backdrop-filter: blur(6px);
    }}
    .dot-h {{ width: 10px; height: 10px; border-radius: 50%; background: #38bdf8; display: inline-block; }}
    .dot-d {{ width: 10px; height: 10px; border-radius: 50%; background: #f87171; display: inline-block; }}
    .dot-s {{ width: 10px; height: 10px; border-radius: 50%; background: #fbbf24; display: inline-block; }}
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
      padding: 14px 16px;
      background: #0b1120;
      display: flex;
      flex-direction: column;
      gap: 11px;
    }}
    .demo-banner {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 12px;
      border-radius: 10px;
      background: rgba(245, 165, 36, 0.14);
      border: 1px solid rgba(245, 165, 36, 0.48);
      color: #fde68a;
      font-size: 12px;
      font-weight: 700;
    }}
    .demo-pill {{
      background: #f59e0b;
      color: #0b1120;
      font-family: "JetBrains Mono", monospace;
      font-size: 11px;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }}
    .panel {{
      background: #131c31;
      border: 1px solid #26344f;
      border-radius: 12px;
      padding: 12px 14px;
    }}
    .panel-title {{
      font-size: 12.5px;
      font-weight: 800;
      color: #7dd3fc;
      letter-spacing: 0.02em;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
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
    .rule-trace {{
      margin-top: 8px;
      padding: 6px 9px;
      border-radius: 7px;
      background: rgba(56, 189, 248, 0.09);
      border: 1px solid rgba(56, 189, 248, 0.28);
      font-size: 11.5px;
      color: #bae6fd;
      line-height: 1.45;
    }}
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
      max-height: 205px;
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
      .layout {{ grid-template-columns: 1fr; grid-template-rows: 50% 50%; }}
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
          <span class="dot-s" style="margin-left:6px"></span> 기준(Seed) 노드
        </div>
        <div class="ctrl-group">
          <span id="physics-status" style="color:#94a3b8">레이아웃 고정</span>
          <button id="toggle-physics" class="ctrl-btn primary" type="button" onclick="togglePhysics()">물리 재개</button>
          <button class="ctrl-btn" type="button" onclick="fitCanvas()">화면 맞춤</button>
          <button class="ctrl-btn" type="button" onclick="resetGraph()">전체 보기</button>
        </div>
      </div>
      <div id="kg-canvas"></div>
    </section>

    <!-- SLAVE: DEMO Banner + Korean Rule-Based Search + 3 Presets + Live Cypher -->
    <aside class="slave" aria-label="Slave 데모 질의 및 Cypher 탐색 패널">
      <div class="demo-banner" role="status">
        <span>⚠ DEMO (Not DB) · 브라우저 내 JSON + Rule-Based 시뮬레이션</span>
        <span class="demo-pill">DEMO · NOT DB</span>
      </div>

      <div class="panel">
        <div class="panel-title">
          <span>🔍 한글 Rule-Based 검색</span>
          <span style="color:#94a3b8;font-weight:600;font-size:11px">인물 · 종족 · 관계 키워드</span>
        </div>
        <div class="search-row">
          <input id="kg-search" class="search-input" type="text" placeholder="예: 탄지로 보호, 혈귀 전투, 우로코다키 훈련..." />
          <button class="ctrl-btn primary" type="button" onclick="runRuleSearch()">실행</button>
          <button class="ctrl-btn" type="button" onclick="resetGraph()">초기화</button>
        </div>
        <div id="rule-trace" class="rule-trace">
          <b>적용 규칙(Rule):</b> 전체 그래프 표시 (한글 키워드 입력 시 매칭 노드·엣지만 Master에 분리 표시)
        </div>
      </div>

      <div class="panel">
        <div class="panel-title"><span>✨ 예제 문장 (클릭 시 한글 검색어 반영 · 그래프 + Cypher 연동)</span></div>
        <div class="preset-list">
          <button class="preset-btn" id="preset-1" type="button" onclick="runPreset(1)">
            <b>예제 1 · 인물 + 보호/협력 규칙</b>
            “카마도 탄지로가 보호하거나 함께 협력한 인물들은?”
          </button>
          <button class="preset-btn" id="preset-2" type="button" onclick="runPreset(2)">
            <b>예제 2 · 라벨(혈귀) + 전투/적대 규칙</b>
            “모든 혈귀와 연결된 전투·적대 관계는?”
          </button>
          <button class="preset-btn" id="preset-3" type="button" onclick="runPreset(3)">
            <b>예제 3 · 관계(훈련·수련) 중심 규칙</b>
            “훈련·수련·지도로 이어진 사제 관계도는?”
          </button>
        </div>
      </div>

      <div class="panel">
        <div class="panel-title">
          <span>⚡ 생성된 Cypher Query (Rule-Based 변환)</span>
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

    // 한글 자연어 → LPG 라벨/관계 타입 Rule-Based 매핑 사전
    const LABEL_RULES = [
      {{ label: '혈귀', keywords: ['혈귀', '귀신', '악귀', '십이귀월'] }},
      {{ label: '인간', keywords: ['인간', '귀살대', '검사', '주(柱)'] }},
    ];

    const RELATION_RULES = [
      {{ name: '보호/방어', types: ['PROTECTS', 'DEFENDS'], keywords: ['보호', '지키', '수호', '방어'] }},
      {{ name: '구조/협력', types: ['RESCUES', 'ALLY_OF'], keywords: ['구조', '구출', '구하', '협력', '동료', '동맹', '함께'] }},
      {{ name: '치료/회복', types: ['HEALS'], keywords: ['치료', '치유', '회복'] }},
      {{ name: '전투/적대', types: ['ATTACKS', 'ENEMY_OF', 'DEFEATS', 'BATTLES'], keywords: ['전투', '적대', '공격', '싸우', '싸운', '싸움', '물리치', '처치', '적'] }},
      {{ name: '훈련/사제', types: ['TRAINS', 'TRAINS_WITH', 'TEACHES', 'GUIDES'], keywords: ['훈련', '수련', '스승', '제자', '가르치', '지도', '사제'] }},
      {{ name: '조우/지인', types: ['KNOWS', 'ENCOUNTERS'], keywords: ['만나', '조우', '지인', '알고'] }},
    ];

    const SHARED_SURNAMES = new Set(['카마도']);
    const ENTITY_RULES = RAW_NODES.map(n => {{
      const parts = n.label.split(' ').filter(p => p.length >= 2 && !SHARED_SURNAMES.has(p));
      const aliases = Array.from(new Set([n.label, ...parts]));
      return {{ id: n.id, name: n.label, group: n.group, aliases }};
    }});

    const PRESET_QUERIES = {{
      1: '카마도 탄지로가 보호하거나 함께 협력한 인물들은?',
      2: '모든 혈귀와 연결된 전투·적대 관계는?',
      3: '훈련·수련·지도로 이어진 사제 관계도는?',
    }};

    // 결정론적 방사형(Radial) 좌표 배치: 검색 결과 서브그래프가 겹치지 않고 즉시 선명하게 표시됨
    function computeRadialPositions(nodeList, seedSet) {{
      const pos = {{}};
      const seeds = nodeList.filter(n => seedSet.has(n.id));
      const others = nodeList.filter(n => !seedSet.has(n.id));

      if (seeds.length === 1 && others.length > 0) {{
        pos[seeds[0].id] = {{ x: 0, y: 0 }};
        const r = Math.max(240, others.length * 24);
        others.forEach((n, i) => {{
          const angle = (2 * Math.PI * i) / others.length - Math.PI / 2;
          pos[n.id] = {{ x: Math.round(r * Math.cos(angle)), y: Math.round(r * Math.sin(angle)) }};
        }});
      }} else if (seeds.length > 1 && others.length > 0) {{
        const rIn = Math.max(150, seeds.length * 28);
        seeds.forEach((n, i) => {{
          const angle = (2 * Math.PI * i) / seeds.length - Math.PI / 2;
          pos[n.id] = {{ x: Math.round(rIn * Math.cos(angle)), y: Math.round(rIn * Math.sin(angle)) }};
        }});
        const rOut = rIn + 190;
        others.forEach((n, i) => {{
          const angle = (2 * Math.PI * i) / others.length - Math.PI / 2;
          pos[n.id] = {{ x: Math.round(rOut * Math.cos(angle)), y: Math.round(rOut * Math.sin(angle)) }};
        }});
      }} else {{
        const r = Math.max(260, nodeList.length * 20);
        nodeList.forEach((n, i) => {{
          const angle = (2 * Math.PI * i) / Math.max(1, nodeList.length) - Math.PI / 2;
          pos[n.id] = {{ x: Math.round(r * Math.cos(angle)), y: Math.round(r * Math.sin(angle)) }};
        }});
      }}
      return pos;
    }}

    function buildVisNode(n, isSeed, xy) {{
      const isHuman = n.group === '인간';
      return {{
        id: n.id,
        label: n.label,
        title: n.title,
        shape: 'dot',
        x: xy.x,
        y: xy.y,
        size: isSeed ? 26 : 19,
        borderWidth: isSeed ? 3.5 : 2,
        color: isSeed
          ? {{ background: '#fbbf24', border: '#ffffff', highlight: {{ background: '#fde047', border: '#ffffff' }} }}
          : (isHuman
              ? {{ background: '#38bdf8', border: '#bae6fd', highlight: {{ background: '#7dd3fc', border: '#ffffff' }} }}
              : {{ background: '#f87171', border: '#fecaca', highlight: {{ background: '#fca5a5', border: '#ffffff' }} }}),
        font: {{ color: '#f8fafc', size: isSeed ? 15 : 13, strokeWidth: 3, strokeColor: '#0f172a' }},
      }};
    }}

    function buildVisEdge(e, isFiltered) {{
      return {{
        id: e.id,
        from: e.from,
        to: e.to,
        label: e.type,
        title: e.from_name + ' -[' + e.type + ']-> ' + e.to_name + (e.episode ? ' (Ep.' + e.episode + ')' : ''),
        arrows: 'to',
        smooth: {{ enabled: true, type: 'curvedCW', roundness: 0.14 }},
        color: isFiltered
          ? {{ color: '#fbbf24', highlight: '#38bdf8', hover: '#7dd3fc' }}
          : {{ color: 'rgba(148, 163, 184, 0.35)', highlight: '#fbbf24', hover: '#38bdf8' }},
        font: {{
          color: isFiltered ? '#fde68a' : '#94a3b8',
          size: isFiltered ? 11 : 9,
          align: 'middle',
          strokeWidth: 2.5,
          strokeColor: '#0f172a',
        }},
        width: isFiltered ? 2.4 : 1.1,
      }};
    }}

    const nodesDS = new vis.DataSet([]);
    const edgesDS = new vis.DataSet([]);
    let network = null;
    let physicsRunning = false;

    function initNetwork() {{
      if (typeof vis === 'undefined') {{
        document.getElementById('kg-canvas').innerHTML =
          '<div style="padding:28px;color:#fca5a5;font-size:14px">⚠ vis-network 스크립트를 불러오지 못했습니다. 네트워크 연결을 확인한 뒤 새로고침해 주세요.</div>';
        return;
      }}
      network = new vis.Network(
        document.getElementById('kg-canvas'),
        {{ nodes: nodesDS, edges: edgesDS }},
        {{
          physics: {{
            enabled: false,
            barnesHut: {{
              gravitationalConstant: -4500,
              centralGravity: 0.25,
              springLength: 185,
              springConstant: 0.04,
              damping: 0.45,
              avoidOverlap: 0.7,
            }},
          }},
          interaction: {{ hover: true, tooltipDelay: 100, navigationButtons: true }},
        }}
      );

      network.on('click', (params) => {{
        if (params.nodes && params.nodes.length === 1) {{
          clearPresetActive();
          const nid = params.nodes[0];
          const node = RAW_NODES.find(n => n.id === nid);
          if (node) {{
            document.getElementById('kg-search').value = node.label;
            runRuleSearch();
          }}
        }}
      }});
    }}

    function fitCanvas() {{
      if (network) network.fit({{ animation: {{ duration: 320, easingFunction: 'easeInOutQuad' }} }});
    }}

    function updatePhysicsUI() {{
      document.getElementById('physics-status').textContent = physicsRunning ? '물리 활성' : '레이아웃 고정';
      document.getElementById('toggle-physics').textContent = physicsRunning ? '정지(고정)' : '물리 재개';
    }}

    function togglePhysics() {{
      if (!network) return;
      physicsRunning = !physicsRunning;
      network.setOptions({{ physics: {{ enabled: physicsRunning }} }});
      updatePhysicsUI();
    }}

    function clearPresetActive() {{
      [1, 2, 3].forEach(i => document.getElementById('preset-' + i).classList.remove('active'));
    }}

    function parseKoreanRules(query) {{
      const q = query.trim();
      const qUpper = q.toUpperCase();

      const matchedEntities = ENTITY_RULES.filter(er => er.aliases.some(al => q.includes(al)));
      const matchedLabels = LABEL_RULES.filter(lr => lr.keywords.some(kw => q.includes(kw))).map(lr => lr.label);

      const relTypeSet = new Set();
      const relRuleNames = [];
      RELATION_RULES.forEach(rr => {{
        const hitKo = rr.keywords.some(kw => q.includes(kw));
        const hitEn = rr.types.some(t => qUpper.includes(t));
        if (hitKo || hitEn) {{
          relRuleNames.push(rr.name);
          rr.types.forEach(t => relTypeSet.add(t));
        }}
      }});

      return {{
        entities: matchedEntities,
        labels: matchedLabels,
        relTypes: Array.from(relTypeSet),
        relRuleNames,
      }};
    }}

    function renderSubgraph(matchedNodeIds, seedNodeIds, matchedEdges, cypherText, modeLabel, ruleDesc, isFiltered) {{
      const nodeSet = new Set(matchedNodeIds);
      const seedSet = new Set(seedNodeIds);
      const displayNodes = RAW_NODES.filter(n => nodeSet.has(n.id));
      const positions = computeRadialPositions(displayNodes, seedSet);

      nodesDS.clear();
      edgesDS.clear();
      nodesDS.add(displayNodes.map(n => buildVisNode(n, isFiltered && seedSet.has(n.id), positions[n.id])));
      edgesDS.add(matchedEdges.map(e => buildVisEdge(e, isFiltered)));

      document.getElementById('cypher-code').textContent = cypherText;
      document.getElementById('rule-trace').innerHTML = '<b>적용 규칙(Rule):</b> ' + ruleDesc;
      document.getElementById('stat-nodes').textContent = `노드 ${{displayNodes.length}} / ${{RAW_NODES.length}}`;
      document.getElementById('stat-edges').textContent = `간선 ${{matchedEdges.length}} / ${{RAW_EDGES.length}}`;
      document.getElementById('stat-mode').textContent = modeLabel;

      const listEl = document.getElementById('result-list');
      if (!matchedEdges.length) {{
        listEl.innerHTML = '<div style="color:#94a3b8;font-size:12.5px;padding:6px">일치하는 규칙 결과가 없습니다. 인물명(예: 탄지로, 루이) 또는 관계(보호, 전투, 훈련)로 검색해 보세요.</div>';
      }} else {{
        listEl.innerHTML = matchedEdges.slice(0, 40).map(e =>
          `<div class="triple-item" onclick="focusPair('${{e.from}}','${{e.to}}')">
             <b>${{e.from_name}}</b>
             <span class="rel-chip">${{e.type}}</span>
             <b>${{e.to_name}}</b>
           </div>`
        ).join('');
      }}

      if (network) {{
        setTimeout(() => network.fit({{ animation: {{ duration: 300 }} }}), 40);
      }}
    }}

    function focusPair(id1, id2) {{
      if (!network) return;
      network.fit({{ nodes: [id1, id2], animation: {{ duration: 300 }} }});
      network.selectNodes([id1, id2]);
    }}

    function runRuleSearch(presetNum = null) {{
      if (presetNum === null) clearPresetActive();
      const raw = (document.getElementById('kg-search').value || '').trim();
      if (!raw) {{ resetGraph(); return; }}

      const parsed = parseKoreanRules(raw);
      const seedIds = new Set();
      parsed.entities.forEach(e => seedIds.add(e.id));
      if (parsed.labels.length) {{
        RAW_NODES.filter(n => parsed.labels.includes(n.group)).forEach(n => seedIds.add(n.id));
      }}

      const relSet = new Set(parsed.relTypes);
      const hasSeed = seedIds.size > 0;
      const hasRel = relSet.size > 0;

      let matchedEdges = [];
      let finalNodes = new Set();
      let cypher = '';
      const traceParts = [];

      if (parsed.entities.length) traceParts.push('인물=[' + parsed.entities.map(e => e.name).join(', ') + ']');
      if (parsed.labels.length) traceParts.push('라벨=[' + parsed.labels.join(', ') + ']');
      if (parsed.relRuleNames.length) traceParts.push('관계=[' + parsed.relRuleNames.join('+') + ' → ' + parsed.relTypes.join('|') + ']');

      if (hasSeed && hasRel) {{
        matchedEdges = RAW_EDGES.filter(e => (seedIds.has(e.from) || seedIds.has(e.to)) && relSet.has(e.type));
        finalNodes = new Set(seedIds);
        matchedEdges.forEach(e => {{ finalNodes.add(e.from); finalNodes.add(e.to); }});
        const relExpr = parsed.relTypes.join('|');
        if (parsed.entities.length === 1 && !parsed.labels.length) {{
          const ent = parsed.entities[0];
          cypher = `MATCH (a:${{ent.group}} {{name: '${{ent.name}}'}})-[r:${{relExpr}}]-(b)\nRETURN a.name AS source, type(r) AS rel, b.name AS target, labels(b) AS label\nLIMIT 25;`;
        }} else if (parsed.labels.length === 1 && !parsed.entities.length) {{
          cypher = `MATCH (n:${{parsed.labels[0]}})-[r:${{relExpr}}]-(m)\nRETURN n.name AS source, type(r) AS rel, m.name AS target\nLIMIT 30;`;
        }} else {{
          const names = Array.from(finalNodes).map(id => RAW_NODES.find(n => n.id === id)?.label).filter(Boolean).slice(0, 4);
          cypher = `MATCH (a)-[r:${{relExpr}}]-(b)\nWHERE a.name IN ${{JSON.stringify(names)}}\nRETURN a.name AS source, type(r) AS rel, b.name AS target\nLIMIT 30;`;
        }}
      }} else if (hasSeed) {{
        matchedEdges = RAW_EDGES.filter(e => seedIds.has(e.from) || seedIds.has(e.to));
        finalNodes = new Set(seedIds);
        matchedEdges.forEach(e => {{ finalNodes.add(e.from); finalNodes.add(e.to); }});
        if (parsed.entities.length === 1 && !parsed.labels.length) {{
          const ent = parsed.entities[0];
          cypher = `MATCH (a:${{ent.group}} {{name: '${{ent.name}}'}})-[r]-(b)\nRETURN a.name AS entity, type(r) AS rel, b.name AS neighbor\nLIMIT 30;`;
        }} else {{
          const lbl = parsed.labels[0] || '인간';
          cypher = `MATCH (n:${{lbl}})-[r]-(m)\nRETURN n.name AS entity, type(r) AS rel, m.name AS connected\nLIMIT 30;`;
        }}
      }} else if (hasRel) {{
        matchedEdges = RAW_EDGES.filter(e => relSet.has(e.type));
        matchedEdges.forEach(e => {{ finalNodes.add(e.from); finalNodes.add(e.to); }});
        const relExpr = parsed.relTypes.join('|');
        cypher = `MATCH (a)-[r:${{relExpr}}]->(b)\nRETURN a.name AS source, type(r) AS rel, b.name AS target\nLIMIT 25;`;
      }} else {{
        traceParts.push('매칭된 규칙 없음 (인물명·혈귀/인간·보호/전투/훈련 등 입력)');
        cypher = `// 매칭된 Rule 없음: '${{raw}}'\nMATCH (a)-[r]-(b)\nWHERE a.name CONTAINS '${{raw}}'\nRETURN a.name, type(r), b.name\nLIMIT 20;`;
      }}

      const modeText = presetNum ? `예제 ${{presetNum}} (Rule)` : 'Rule-Based 검색';
      renderSubgraph(finalNodes, seedIds, matchedEdges, cypher, modeText, traceParts.join(' + '), true);
    }}

    function runPreset(num) {{
      clearPresetActive();
      document.getElementById('preset-' + num).classList.add('active');
      document.getElementById('kg-search').value = PRESET_QUERIES[num];
      runRuleSearch(num);
    }}

    function resetGraph() {{
      clearPresetActive();
      document.getElementById('kg-search').value = '';
      renderSubgraph(
        RAW_NODES.map(n => n.id),
        [],
        RAW_EDGES,
        `MATCH (a)-[r]->(b)\nRETURN a.name AS source, type(r) AS rel, b.name AS target\nLIMIT 50;`,
        '전체 보기',
        '전체 그래프 표시 (한글 키워드 입력 시 매칭 노드·엣지만 Master에 분리 표시)',
        false
      );
    }}

    document.getElementById('kg-search').addEventListener('keydown', (ev) => {{
      if (ev.key === 'Enter') runRuleSearch();
    }});

    function copyCypher(btn) {{
      const txt = document.getElementById('cypher-code').textContent;
      navigator.clipboard?.writeText(txt);
      const prev = btn.textContent;
      btn.textContent = '✓ 복사됨';
      setTimeout(() => {{ btn.textContent = prev; }}, 1200);
    }}

    initNetwork();
    resetGraph();
  </script>
</body>
</html>
"""
    out_path.write_text(html_doc, encoding="utf-8")

    visualizer.render_cli_table(
        "Ch.10 LPG Knowledge Graph Summary (Master-Slave DEMO · Rule-Based)",
        ["Metric", "Value"],
        [
            ["Nodes", len(nodes)],
            ["Total Relationships", len(rels)],
            ["Unique Edge Triples", len(unique_edges)],
            ["Interactive UI", "Master-Slave DEMO (Not DB) + Instant Radial Subgraph Filtering"],
        ],
    )
    visualizer.render_cli_panel("HTML Saved", str(out_path))
    return out_path


if __name__ == "__main__":
    main()
