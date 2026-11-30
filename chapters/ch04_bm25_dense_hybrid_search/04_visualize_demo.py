"""Ch.04 시각화: BM25 vs Dense vs RRF 순위·점수 차이 및 문서 제목 명시."""

from __future__ import annotations

import html
import importlib.util
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    spec = importlib.util.spec_from_file_location("rrf_mod", Path(__file__).resolve().parent / "03_rrf_hybrid_fusion.py")
    rrf_mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(rrf_mod)

    queries_df = pd.read_csv(config.EVAL_DATAS_DIR / "queries.csv")
    q_row = queries_df.iloc[8]  # Q9: 판소리 춘향가 줄거리와 공연 특징 (BM25 vs Dense 순위 차이 명확)
    query = str(q_row["query_text"])
    relevant_map = dict(
        pair.split("=") for pair in str(q_row["relevant_doc_ids"]).split(";") if "=" in pair
    )

    top_rows = rrf_mod.rrf_search_detailed(query, top_n=6)
    cli_rows = [
        [
            f"{r['doc_id']} ({r['title']})",
            f"#{r['bm25_rank']} ({r['bm25_score']:.2f})",
            f"#{r['dense_rank']} ({r['dense_score']:.3f})",
            f"#{r['rrf_rank']} ({r['rrf_score']:.4f})",
            f"정답(점수 {relevant_map[r['doc_id']]})" if r["doc_id"] in relevant_map else "-",
        ]
        for r in top_rows
    ]
    visualizer.render_cli_table(
        f"Ch.04 BM25 vs Dense vs RRF 비교 | 질의: {query}",
        ["문서 (doc_id + 제목)", "BM25 순위(점수)", "Dense 순위(점수)", "RRF 최종", "Golden 정답"],
        cli_rows,
    )

    # 2-Panel Plotly: 좌(순위 변동 Slope), 우(BM25 정규화 vs Dense 점수 비교)
    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("검색 방식별 순위 변동 (1위가 최상단)", "정규화 점수 비교 (BM25 키워드 vs Dense 의미)"),
    )
    max_bm = max((r["bm25_score"] for r in top_rows), default=1.0) or 1.0
    labels = [f"{r['doc_id']}: {r['title'][:12]}" for r in top_rows]

    for r in top_rows:
        tag = f"★{r['doc_id']} ({r['title']})" if r["doc_id"] in relevant_map else f"{r['doc_id']} ({r['title']})"
        fig.add_trace(
            go.Scatter(
                x=["BM25 (키워드)", "Dense (문자 N-gram)", "RRF (융합)"],
                y=[r["bm25_rank"], r["dense_rank"], r["rrf_rank"]],
                mode="lines+markers+text",
                name=tag,
                text=[f"#{r['bm25_rank']}", f"#{r['dense_rank']}", f"#{r['rrf_rank']}"],
                textposition="top center",
                hovertext=f"{tag}<br>{r['snippet']}",
            ),
            row=1,
            col=1,
        )

    fig.add_trace(
        go.Bar(name="BM25 (정규화)", x=labels, y=[round(r["bm25_score"] / max_bm, 3) for r in top_rows], marker_color="#fbbf24"),
        row=1,
        col=2,
    )
    fig.add_trace(
        go.Bar(name="Dense (코사인)", x=labels, y=[r["dense_score"] for r in top_rows], marker_color="#38bdf8"),
        row=1,
        col=2,
    )
    fig.update_yaxes(autorange="reversed", title_text="순위 (1 = Top)", row=1, col=1)
    fig.update_yaxes(title_text="유사도 / 정규화 점수", row=1, col=2)
    fig.update_layout(
        title=f"Ch.04 BM25 vs Dense vs RRF 차이 분석 — 질의: '{query}'",
        barmode="group",
        template="plotly_dark",
        height=520,
    )

    chart_html = fig.to_html(full_html=False, include_plotlyjs="cdn")
    table_rows_html = "".join(
        f"<tr><td><b>{html.escape(r['doc_id'])}</b></td><td>{html.escape(r['title'])}</td>"
        f"<td>{html.escape(r['snippet'])}</td><td>#{r['bm25_rank']} ({r['bm25_score']:.2f})</td>"
        f"<td>#{r['dense_rank']} ({r['dense_score']:.3f})</td><td class='ok'>#{r['rrf_rank']}</td>"
        f"<td>{'<span class=\"ok\">정답(등급 '+relevant_map[r['doc_id']]+')</span>' if r['doc_id'] in relevant_map else '-'}</td></tr>"
        for r in top_rows
    )
    legend_card = f"""
    <div class="card">
      <h3>문서 ID(D??) 의미 및 검색 방식별 차이 표 (질의: {html.escape(query)})</h3>
      <p><b>해설:</b> <code>D??</code>는 <code>datas/raw/documents.csv</code>의 문서 고유 번호입니다.
      키워드 정확 매칭(BM25)과 의미·형태소 유사도(Dense)의 순위가 엇갈릴 때 RRF가 두 순위를 결합해 정답 문서를 상위로 끌어올립니다.</p>
      <table>
        <tr><th>doc_id</th><th>문서 제목</th><th>내용 요약</th><th>BM25</th><th>Dense</th><th>RRF 최종</th><th>정답 여부</th></tr>
        {table_rows_html}
      </table>
    </div>"""

    out = visualizer.save_html_card(
        "ch04_rrf_bump_chart.html",
        "Ch.04 BM25 vs Dense vs RRF 차이 및 문서별 상세 비교",
        f'<div class="card">{chart_html}</div>{legend_card}',
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
