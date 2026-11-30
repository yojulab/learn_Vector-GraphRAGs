"""Ch.04 시각화: BM25 vs Dense vs RRF 순위 변동 슬로프 차트(Bump Chart)."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    docs_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    query = str(pd.read_csv(config.EVAL_DATAS_DIR / "queries.csv").iloc[0]["query_text"])

    bm25 = BM25Okapi([c.split() for c in docs_df["content"]])
    bm_scores = bm25.get_scores(query.split())
    bm_rank = {docs_df.iloc[i]["doc_id"]: r + 1 for r, i in enumerate(bm_scores.argsort()[::-1])}

    vec = TfidfVectorizer().fit(docs_df["content"])
    dn_scores = cosine_similarity(vec.transform([query]), vec.transform(docs_df["content"])).flatten()
    dn_rank = {docs_df.iloc[i]["doc_id"]: r + 1 for r, i in enumerate(dn_scores.argsort()[::-1])}

    rrf_scores = {d: 1 / (60 + bm_rank[d]) + 1 / (60 + dn_rank[d]) for d in docs_df["doc_id"]}
    top_docs = [d for d, _ in sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:5]]
    rrf_rank = {d: i + 1 for i, d in enumerate(top_docs)}

    rows = [[d, bm_rank[d], dn_rank[d], rrf_rank[d]] for d in top_docs]
    visualizer.render_cli_table(f"Ch.04 RRF Rank Shift ({query})", ["doc_id", "BM25 Rank", "Dense Rank", "RRF Final Rank"], rows)

    fig = go.Figure()
    for d in top_docs:
        fig.add_trace(go.Scatter(x=["BM25", "Dense", "RRF"], y=[bm_rank[d], dn_rank[d], rrf_rank[d]], mode="lines+markers+text", name=d, text=[d, d, d], textposition="top center"))
    fig.update_yaxes(autorange="reversed", title="Rank (1 = Top)")
    fig.update_layout(title=f"Ch.04 BM25 → Dense → RRF 순위 변동 ({query})", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch04_rrf_bump_chart.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
