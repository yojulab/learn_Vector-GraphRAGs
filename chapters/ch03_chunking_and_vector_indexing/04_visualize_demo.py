"""Ch.03 시각화: 4종 청킹 전략 경계 하이라이트 & 전략별 청크 수 비교 차트."""

from __future__ import annotations

import html
import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from langchain_text_splitters import RecursiveCharacterTextSplitter
from plotly.subplots import make_subplots

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402

STRATEGIES = [
    ("1. 고정 미세 (size=60, overlap=0)", 60, 0, ["\n\n", "\n", " ", ""]),
    ("2. 소형 슬라이딩 (size=80, overlap=15)", 80, 15, ["\n\n", "\n", " ", ""]),
    ("3. 중형 균형 (size=150, overlap=30)", 150, 30, ["\n\n", "\n", " ", ""]),
    ("4. 문장 경계 보존 (size=120, overlap=20)", 120, 20, [". ", "! ", "? ", "\n\n", "\n", " "]),
]


def main() -> Path:
    docs_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    sample_title = str(docs_df.iloc[0]["title"])
    sample_text = str(docs_df.iloc[0]["content"])
    colors = ["#1d4ed8", "#047857", "#b45309", "#6d28d9", "#be185d"]

    rows = []
    cards = []
    chart_names, total_counts, avg_lengths = [], [], []

    for name, size, overlap, seps in STRATEGIES:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=size, chunk_overlap=overlap, separators=seps
        )
        all_chunks = splitter.split_text("\n".join(docs_df["content"].tolist()))
        doc1_chunks = splitter.split_text(sample_text)
        avg_len = round(sum(len(c) for c in doc1_chunks) / max(1, len(doc1_chunks)), 1)

        rows.append([name, len(doc1_chunks), len(all_chunks), avg_len])
        chart_names.append(name.split(" (")[0])
        total_counts.append(len(doc1_chunks))
        avg_lengths.append(avg_len)

        spans = "".join(
            f'<span class="chunk" style="background:{colors[i % len(colors)]}">'
            f'#{i + 1} ({len(c)}자): {html.escape(c)}</span>'
            for i, c in enumerate(doc1_chunks)
        )
        cards.append(
            f'<div class="card"><h3>{html.escape(name)} — 문서1 청크 {len(doc1_chunks)}개 (평균 {avg_len}자)</h3>{spans}</div>'
        )

    visualizer.render_cli_table(
        f"Ch.03 4종 청킹 전략 비교 (샘플: D1 {sample_title})",
        ["전략", "D1 청크 수", "전체 청크 수", "D1 평균 길이"],
        rows,
    )

    fig = make_subplots(
        rows=1,
        cols=2,
        subplot_titles=("D1 문서 생성 청크 수 (많을수록 잘게 분할)", "D1 청크 평균 길이 (자)"),
    )
    fig.add_trace(go.Bar(x=chart_names, y=total_counts, marker_color="#38bdf8", name="청크 수"), row=1, col=1)
    fig.add_trace(go.Bar(x=chart_names, y=avg_lengths, marker_color="#4ade80", name="평균 길이"), row=1, col=2)
    fig.update_layout(title="Ch.03 4종 청킹 전략 정량 비교", template="plotly_dark", height=380, showlegend=False)
    chart_html = fig.to_html(full_html=False, include_plotlyjs="cdn")

    out = visualizer.save_html_card(
        "ch03_chunk_boundaries.html",
        f"Ch.03 4종 청킹 전략별 경계 하이라이트 (D1: {sample_title})",
        f'<div class="card">{chart_html}</div>' + "".join(cards),
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
