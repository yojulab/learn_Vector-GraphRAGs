"""Ch.18 시각화: FastAPI · MCP 서빙 현황 & 온라인 피드백 환류 대시보드."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    fb_file = config.EVAL_DATAS_DIR / "feedback_candidates.jsonl"
    fb_count = len([ln for ln in fb_file.read_text(encoding="utf-8").splitlines() if ln.strip()]) if fb_file.exists() else 0
    rows = [
        ["FastAPI Server", "01_fastapi_agent_server.py", "Track A(Neo4j) / Track B(AGE) 통합 REST API 서빙"],
        ["MCP GraphDB Server", "02_mcp_graphdb_server.py", "Read-Only Cypher & DB 상태 점검 Stdio 도구 6종"],
        ["Online Feedback Loop", f"feedback_candidates.jsonl ({fb_count}건)", "사용자 오답 교정 내역을 다음 사이클 Golden Set으로 환류"],
    ]
    visualizer.render_cli_table("Ch.18 Production Serving & Feedback Loop", ["Component", "Module / Artifact", "Role"], rows)

    table_html = "".join(
        f"<tr><td><b>{html.escape(r[0])}</b></td><td><code>{html.escape(r[1])}</code></td><td>{html.escape(r[2])}</td></tr>"
        for r in rows
    )
    body = f"""
  <div class="callout">
    <b>💡 프로덕션 닫힌 순환(Closed-Loop LLMOps):</b>
    서빙은 끝이 아니라 시작입니다. <b>FastAPI</b>로 Track A/B를 통합 제공하고, <b>Read-Only MCP</b>로 외부 AI 에이전트의 쓰기 위험을 차단하며,
    운영 중 수집된 사용자 교정 답변은 <code>feedback_candidates.jsonl</code>을 거쳐 <b>Ch.14 Golden Dataset &rarr; Ch.17 CI 회귀 게이트</b>로 자동 환류됩니다.
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div class="k-label">REST API Track</div><div class="k-val ok">Dual-Track</div><div class="k-sub">Neo4j(v3) + AGE(v4)</div></div>
    <div class="kpi"><div class="k-label">MCP Read-Only Tools</div><div class="k-val">6 Tools</div><div class="k-sub">DELETE/MERGE 원천 차단</div></div>
    <div class="kpi"><div class="k-label">수집된 피드백 후보</div><div class="k-val warn">{fb_count}건</div><div class="k-sub">feedback_candidates.jsonl</div></div>
    <div class="kpi"><div class="k-label">CI 회귀 게이트 연동</div><div class="k-val ok">Active</div><div class="k-sub">Faithfulness ≥ 0.80</div></div>
  </div>
  <div class="card">
    <h3>프로덕션 서빙 &amp; 환류 컴포넌트</h3>
    <table>
      <thead><tr><th>컴포넌트</th><th>모듈 / 산출물</th><th>역할</th></tr></thead>
      <tbody>{table_html}</tbody>
    </table>
  </div>
  <div class="grid-2">
    <div class="card">
      <h3>FastAPI 질의 테스트 예시</h3>
      <pre>curl -X POST http://localhost:8000/ask \\
  -H "Content-Type: application/json" \\
  -d '{{"query": "탄지로의 스승 우로코다키의 또 다른 제자는?", "track": "neo4j"}}'</pre>
    </div>
    <div class="card">
      <h3>MCP GraphDB Read-Only 자가 검증</h3>
      <pre>python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test
# check_all_dbs_status, inspect_neo4j_schema, run_readonly_cypher 등 6종 검증</pre>
    </div>
  </div>"""
    out = visualizer.save_html_card(
        "ch18_serving_dashboard.html",
        "Ch.18 FastAPI · Read-Only MCP 서빙 & 피드백 환류 대시보드",
        body,
        subtitle="운영 서빙, 안전한 에이전트 도구 격리, 온라인 피드백의 Golden Dataset 환류 구조",
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
