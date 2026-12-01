"""Ch.06 시각화: 1-Hop vs 2-Hop 멀티홉 단절 시각화 (VectorRAG 한계 & GraphRAG 도입 당위성)."""

from __future__ import annotations

import csv
import html
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    with (config.EVAL_DATAS_DIR / "queries_multihop.csv").open(encoding="utf-8-sig", newline="") as f:
        mh_rows = list(csv.DictReader(f))
    q = mh_rows[0]
    rows = [[q["query_id"], q["query_text"], q["hop1_relevant_ids"], q["hop2_relevant_ids"]]]
    visualizer.render_cli_table("Ch.06 Multihop Failure Gap", ["ID", "Query", "1-Hop (Found)", "2-Hop (Vector Misses)"], rows)

    table_rows = "".join(
        f"<tr><td><code>{html.escape(str(r['query_id']))}</code></td>"
        f"<td>{html.escape(str(r['query_text']))}</td>"
        f"<td><span class='badge badge-ok'>{html.escape(str(r['hop1_relevant_ids']))}</span></td>"
        f"<td><span class='badge badge-bad'>{html.escape(str(r['hop2_relevant_ids']))}</span></td></tr>"
        for r in mh_rows[:5]
    )

    extra = f"""
  <div class="callout">
    <b>💡 왜 단일 VectorRAG는 2-Hop에서 실패할까?</b>
    VectorRAG는 질문과 <b>표면적으로 비슷한 1-Hop 문서</b>까지는 잘 찾지만, 그 문서 속 개체(예: 작성자/스승/소속)를 따라
    <b>연쇄적으로 연결된 2-Hop 문서</b>로 점프할 링크(Edge)가 없습니다. 바로 이 단절이 <b>GraphRAG 도입의 결정적 이유</b>입니다.
  </div>
  <div class="grid-2">
    <div class="card">
      <h3><span class="badge badge-ok">1-Hop · VectorRAG 성공 구간</span></h3>
      <p>질문 키워드(예: 작성자명·인물명)와 직접 유사도가 높은 1차 문서를 Top-K로 회수합니다.</p>
      <p><b>예시 질의:</b> <code>{html.escape(str(q['query_text']))}</code></p>
      <p><b>회수 문서:</b> <span class="ok">{html.escape(str(q['hop1_relevant_ids']))}</span></p>
    </div>
    <div class="card">
      <h3><span class="badge badge-bad">2-Hop · VectorRAG 단절 구간</span></h3>
      <p>1차 문서에서 얻은 속성/관계를 다시 키(Key)로 삼아 다른 문서를 찾아야 하므로 <b>단일 임베딩 검색이 끊어집니다.</b></p>
      <p><b>누락되는 정답 문서:</b> <span class="bad">{html.escape(str(q['hop2_relevant_ids']))}</span></p>
      <p><b>해결책:</b> <code>MATCH (a)-[:REL]->(b)-[:REL]->(c)</code> 그래프 경로 탐색 (Ch.10~13)</p>
    </div>
  </div>
  <div class="card">
    <h3>실측 Multi-Hop 평가 질의 샘플 (<code>queries_multihop.csv</code>)</h3>
    <table>
      <thead><tr><th>ID</th><th>멀티홉 질의</th><th>1-Hop 근거 (Vector 회수)</th><th>2-Hop 정답 (Vector 누락)</th></tr></thead>
      <tbody>{table_rows}</tbody>
    </table>
  </div>"""

    mermaid = f"""flowchart LR
  Q["질의: {q['query_text'][:26]}..."] --> H1["1-Hop 문서 회수 성공: {q['hop1_relevant_ids']}"]
  H1 -. "단일 벡터 검색 단절 (관계 Edge 부재)" .-> H2["2-Hop 정답 누락: {q['hop2_relevant_ids']}"]
  H1 == "GraphRAG 경로 탐색 (Ch.10~13)" ==> H2
  style H1 fill:#064e3b,stroke:#34d399,color:#ecfdf5
  style H2 fill:#7f1d1d,stroke:#f87171,color:#fef2f2"""
    out = visualizer.save_mermaid_html(
        "ch06_multihop_gap.html",
        "Ch.06 1-Hop vs 2-Hop 멀티홉 검색 단절 분석",
        mermaid,
        "단일 벡터 유사도 검색의 2-Hop 단절 지점과 GraphRAG 전환 필요성을 시각화합니다.",
        extra_html=extra,
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
