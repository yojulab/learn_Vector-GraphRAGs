"""Ch.13 시각화: 인터랙티브 Hybrid 라우팅 시뮬레이터 & Self-Healing Cypher Diff."""

from __future__ import annotations

import html
import importlib.util
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    spec = importlib.util.spec_from_file_location("ch13_r", Path(__file__).resolve().parent / "01_router_and_self_healing_cypher.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)

    broken = "MATCH (a)-[:fights]->(b) RETURN a, b"
    healed = mod.self_heal_cypher(broken, "Relationship type")
    samples = [
        ("카마도 탄지로가 사용하는 호흡은?", mod.route_query("카마도 탄지로가 사용하는 호흡은?"), "단일 사실(Factual) 질의 → 빠른 Vector 검색 경로로 분기"),
        ("탄지로의 스승 우로코다키의 또 다른 제자는?", mod.route_query("탄지로의 스승 우로코다키의 또 다른 제자는?"), "2-Hop 사제 관계 탐색 → GraphDB(Cypher) 경로로 분기"),
        ("나타구모산 에피소드에서 루이와 싸운 인물들의 관계는?", mod.route_query("나타구모산 에피소드에서 루이와 싸운 인물들의 관계는?"), "문맥 서술 + 인물 관계 복합 질의 → Vector + Graph Hybrid 경로"),
        ("탄지로의 2026년 서울 방문 일정은?", mod.route_query("탄지로의 2026년 서울 방문 일정은?"), "도메인 외(Out-of-Domain) 질의 → 환각 방지를 위해 Abstain(답변 거부)"),
    ]
    visualizer.render_cli_table("Ch.13 Dynamic Query Routing", ["Query", "Route"], [(q, r) for q, r, _ in samples])
    visualizer.render_cli_panel("Self-Healing Cypher Diff", f"- Before: {broken}\n+ After : {healed}")

    samples_json = json.dumps(
        [{"q": q, "route": r, "why": why} for q, r, why in samples],
        ensure_ascii=False,
    )
    buttons_html = "".join(
        f'<button type="button" class="btn" id="rbtn-{i}" onclick="selectRoute({i})">{i + 1}. {html.escape(q)}</button>'
        for i, (q, _, _) in enumerate(samples)
    )
    rows_html = "".join(
        f"<tr><td>{html.escape(q)}</td><td><span class='badge'>{html.escape(r)}</span></td><td>{html.escape(why)}</td></tr>"
        for q, r, why in samples
    )

    body = f"""
  <div class="callout">
    <b>💡 Hybrid GraphRAG 에이전트의 2대 안전장치:</b>
    (1) 모든 질문을 GraphDB로 보내지 않고 의도에 따라 <code>vector / graph / hybrid / abstain</code>으로 동적 분기하며,
    (2) LLM이 잘못된 Cypher 구문(소문자 관계명·<code>LIMIT</code> 누락 등)을 생성하면 <b>Self-Healing 루프가 스키마 규칙으로 자동 교정 후 재실행</b>합니다.
  </div>
  <div class="card">
    <h3>1. 인터랙티브 의도 라우터 시뮬레이터 (질의를 클릭해 보세요)</h3>
    <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px">{buttons_html}</div>
    <div id="route-preview" style="padding:14px 16px;border-radius:10px;background:#020617;border:1px solid #334155"></div>
  </div>
  <div class="card">
    <h3>2. Self-Healing Cypher 자동 교정 Diff</h3>
    <p style="color:#94a3b8;font-size:13.5px;margin-top:0">소문자 관계 타입(<code>:fights</code>) 및 <code>LIMIT</code> 누락 오류 감지 시 자동 복구</p>
    <pre><span class="bad">- Before: {html.escape(broken)}</span>
<span class="ok">+ After : {html.escape(healed)}</span></pre>
  </div>
  <div class="card">
    <h3>3. 4대 분기 정책 요약</h3>
    <table>
      <thead><tr><th>예시 질의</th><th>선택 경로</th><th>라우팅 판단 근거</th></tr></thead>
      <tbody>{rows_html}</tbody>
    </table>
  </div>
  <script>
    const SAMPLES = {samples_json};
    function selectRoute(idx) {{
      SAMPLES.forEach((_, i) => document.getElementById('rbtn-' + i).classList.toggle('active', i === idx));
      const s = SAMPLES[idx];
      const badgeCls = s.route === 'abstain' ? 'badge-bad' : (s.route === 'vector' ? 'badge' : 'badge-ok');
      document.getElementById('route-preview').innerHTML =
        `<div style="margin-bottom:6px"><span class="badge ${{badgeCls}}">ROUTE: ${{s.route.toUpperCase()}}</span></div>` +
        `<div style="font-size:15px;font-weight:700;color:#f8fafc">질의: ${{s.q}}</div>` +
        `<div style="font-size:13.5px;color:#94a3b8;margin-top:4px">판단 근거: ${{s.why}}</div>`;
    }}
    selectRoute(1);
  </script>"""
    out = visualizer.save_html_card(
        "ch13_hybrid_router.html",
        "Ch.13 동적 의도 라우터 & Self-Healing Cypher 시뮬레이터",
        body,
        subtitle="LangGraph 조건부 분기로 Vector/Graph/Hybrid/Abstain을 선택하고 Cypher 오류를 자가 수정합니다.",
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
