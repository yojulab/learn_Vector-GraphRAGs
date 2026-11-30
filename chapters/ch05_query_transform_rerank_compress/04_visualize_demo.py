"""Ch.05 시각화: 문맥 압축(Contextual Compression) 전후 길이 및 절감률 비교."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    raw_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    comp_df = pd.read_csv(config.PROCESSED_DATAS_DIR / "compressed_documents.csv")
    merged = raw_df.merge(comp_df, on="doc_id", suffixes=("_raw", "_comp")).head(8)
    merged["raw_len"] = merged["content_raw"].str.len()
    merged["comp_len"] = merged["content_comp"].str.len()
    merged["saved_pct"] = ((1 - merged["comp_len"] / merged["raw_len"]) * 100).round(1)

    rows = [[r["doc_id"], r["raw_len"], r["comp_len"], f"{r['saved_pct']}%"] for _, r in merged.iterrows()]
    visualizer.render_cli_table("Ch.05 Contextual Compression Before/After", ["doc_id", "Raw Chars", "Compressed", "Saved %"], rows)

    fig = go.Figure(data=[
        go.Bar(name="Raw", x=merged["doc_id"], y=merged["raw_len"], marker_color="#64748b"),
        go.Bar(name="Compressed", x=merged["doc_id"], y=merged["comp_len"], marker_color="#38bdf8"),
    ])
    fig.update_layout(barmode="group", title="Ch.05 문맥 압축 전후 문서 길이 비교", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch05_compression_chart.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
