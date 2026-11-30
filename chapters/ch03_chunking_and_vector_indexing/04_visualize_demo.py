"""Ch.03 시각화: 청킹 경계 하이라이트 & 전략별 청크 수 비교."""

from __future__ import annotations

import html
import sys
from pathlib import Path

import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    docs_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    sample_text = str(docs_df.iloc[0]["content"])
    colors = ["#1d4ed8", "#047857", "#b45309", "#6d28d9"]

    rows = []
    cards = []
    for size, overlap in [(80, 15), (150, 30)]:
        chunks = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap).split_text(sample_text)
        rows.append([f"size={size}, overlap={overlap}", len(chunks), f"{sum(len(c) for c in chunks)/len(chunks):.1f}"])
        spans = "".join(
            f'<span class="chunk" style="background:{colors[i % len(colors)]}">#{i+1}: {html.escape(c)}</span>'
            for i, c in enumerate(chunks)
        )
        cards.append(f'<div class="card"><h3>chunk_size={size}, overlap={overlap} ({len(chunks)} chunks)</h3>{spans}</div>')

    visualizer.render_cli_table("Ch.03 Chunking Boundary Summary", ["Strategy", "Chunks (Doc 1)", "Avg Length"], rows)
    out = visualizer.save_html_card("ch03_chunk_boundaries.html", "Ch.03 청킹 전략별 경계 하이라이트", "".join(cards))
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
