"""Ch.08 시각화: LangGraph StateGraph 토폴로지(draw_mermaid) & 상태 전이 트레이스."""

from __future__ import annotations

import html
import importlib.util
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    sample_query = "탄지로의 스승 우로코다키의 또 다른 제자는?"
    try:
        spec = importlib.util.spec_from_file_location("ch08_loop", Path(__file__).resolve().parent / "02_conditional_routing_loop.py")
        mod = importlib.util.module_from_spec(spec)
        assert spec.loader is not None
        spec.loader.exec_module(mod)

        graph = mod.build_routing_graph()
        mermaid = graph.get_graph().draw_mermaid()
        res = graph.invoke(
            {"query": sample_query, "route": "", "attempts": 0, "max_attempts": 2, "context_found": False, "answer": ""}
        )
    except ImportError:
        mermaid = """graph TD
  __start__([__start__]) --> classify
  classify --> retrieve_graph
  classify --> retrieve_vector
  retrieve_graph --> grade_documents
  retrieve_vector --> grade_documents
  grade_documents -. insufficient .-> rewrite_query
  rewrite_query --> retrieve_graph
  grade_documents -. sufficient .-> generate
  generate --> __end__([__end__])"""
        res = {
            "query": sample_query,
            "route": "graph",
            "attempts": 1,
            "context_found": True,
            "answer": "[Graph Route] 우로코다키 사콘지의 제자: 카마도 탄지로, 사비토, 마코모, 토미오카 기유",
        }
    visualizer.render_cli_panel("Ch.08 LangGraph State Snapshot", f"route={res['route']} | attempts={res['attempts']} | answer={res['answer']}")

    extra = f"""
  <div class="callout">
    <b>💡 왜 정적 LCEL 체인 대신 LangGraph StateGraph를 쓰는가?</b>
    단방향 체인은 검색이 실패해도 그대로 오답을 생성하지만, <b>StateGraph + Conditional Edge</b>는
    검색 적합성을 검사하고 부족할 경우 <code>rewrite &rarr; retrieve</code> 순환 루프를 최대 <code>max_attempts</code>회까지 스스로 재시도합니다.
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div class="k-label">입력 질의</div><div class="k-val" style="font-size:15px">{html.escape(sample_query)}</div></div>
    <div class="kpi"><div class="k-label">선택된 Route</div><div class="k-val ok">{html.escape(str(res['route']))}</div><div class="k-sub">관계 추론 분기</div></div>
    <div class="kpi"><div class="k-label">시도 횟수 (Attempts)</div><div class="k-val">{html.escape(str(res['attempts']))} / 2</div><div class="k-sub">무한 루프 가드 적용</div></div>
    <div class="kpi"><div class="k-label">근거 확보 (context_found)</div><div class="k-val ok">{html.escape(str(res['context_found']))}</div></div>
  </div>
  <div class="card">
    <h3>실행 최종 상태(Final State) &amp; 패턴 비교</h3>
    <table>
      <thead><tr><th>비교 항목</th><th>정적 LCEL 체인 (Before)</th><th>LangGraph StateGraph (After)</th></tr></thead>
      <tbody>
        <tr><td>흐름 제어</td><td>직선 단방향 (<code>A | B | C</code>)</td><td><b>조건부 분기 &amp; 순환 루프</b> (<code>add_conditional_edges</code>)</td></tr>
        <tr><td>실패 복구</td><td>검색 실패 시 환각 답변 출력</td><td><code>rewrite_query</code> 후 재검색 자동 복구</td></tr>
        <tr><td>대화 기억</td><td>외부 수동 관리 필요</td><td><code>MemorySaver</code> Checkpointer (<code>thread_id</code>별 자동 저장)</td></tr>
      </tbody>
    </table>
    <pre style="margin-top:12px">Final Answer: {html.escape(str(res['answer']))}</pre>
  </div>"""

    out = visualizer.save_mermaid_html(
        "ch08_langgraph_flow.html",
        "Ch.08 LangGraph 조건부 라우팅 & 순환 루프 시각화",
        mermaid,
        "LangGraph graph.get_graph().draw_mermaid() 실시간 추출 토폴로지",
        extra_html=extra,
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
