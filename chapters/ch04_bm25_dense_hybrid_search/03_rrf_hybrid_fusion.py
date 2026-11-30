"""Ch.04 - 03: BM25 + Dense RRF(Reciprocal Rank Fusion) 하이브리드 검색 (문서 제목 포함)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd  # noqa: E402
from rank_bm25 import BM25Okapi  # noqa: E402
from sklearn.feature_extraction.text import TfidfVectorizer  # noqa: E402
from sklearn.metrics.pairwise import cosine_similarity  # noqa: E402

import config  # noqa: E402  # loads .env.local centrally


def rrf_search_detailed(query: str, k: int = 60, top_n: int = 5) -> list[dict]:
    """Return BM25, Dense, and RRF rank/score breakdown with document titles."""
    docs_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    corpus = (docs_df["title"] + " " + docs_df["content"]).tolist()

    bm25 = BM25Okapi([c.split() for c in corpus])
    bm_scores = bm25.get_scores(query.split())
    bm_order = bm_scores.argsort()[::-1]
    bm_rank = {docs_df.iloc[i]["doc_id"]: r + 1 for r, i in enumerate(bm_order)}

    vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)).fit(corpus)
    dn_scores = cosine_similarity(vec.transform([query]), vec.transform(corpus)).flatten()
    dn_order = dn_scores.argsort()[::-1]
    dn_rank = {docs_df.iloc[i]["doc_id"]: r + 1 for r, i in enumerate(dn_order)}

    rows = []
    for idx, row in docs_df.iterrows():
        did = row["doc_id"]
        rrf = 1 / (k + bm_rank[did]) + 1 / (k + dn_rank[did])
        rows.append(
            {
                "doc_id": did,
                "title": row["title"],
                "snippet": str(row["content"])[:70] + "...",
                "bm25_rank": bm_rank[did],
                "bm25_score": round(float(bm_scores[idx]), 4),
                "dense_rank": dn_rank[did],
                "dense_score": round(float(dn_scores[idx]), 4),
                "rrf_score": round(float(rrf), 5),
            }
        )
    rows.sort(key=lambda x: x["rrf_score"], reverse=True)
    for r, item in enumerate(rows, start=1):
        item["rrf_rank"] = r
    return rows[:top_n]


if __name__ == "__main__":
    queries_df = pd.read_csv(config.EVAL_DATAS_DIR / "queries.csv")
    q_row = queries_df.iloc[8]  # Q9: 판소리 춘향가 줄거리와 공연 특징 (BM25 vs Dense 순위 교차 뚜렷)
    print("Query:", q_row["query_text"], "| Expected:", q_row["relevant_doc_ids"])
    for item in rrf_search_detailed(str(q_row["query_text"]), top_n=5):
        print(
            f" - #{item['rrf_rank']} {item['doc_id']} ({item['title']}): "
            f"BM25=#{item['bm25_rank']}({item['bm25_score']}), "
            f"Dense=#{item['dense_rank']}({item['dense_score']}), RRF={item['rrf_score']}"
        )
