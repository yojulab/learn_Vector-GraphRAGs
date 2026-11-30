"""Ch.05 - 02: Reranking 실험 (1차 후보 추출 후 정밀 재정렬)."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd
from rank_bm25 import BM25Okapi

docs_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
query = '제주도 올레길 트레킹 코스 추천'
bm25 = BM25Okapi([c.split() for c in docs_df['content']])
scores = bm25.get_scores(query.split())
candidates = docs_df.iloc[scores.argsort()[::-1][:5]].copy()
q_tokens = set(query.split())
candidates['rerank_overlap'] = candidates['content'].apply(lambda c: sum(1 for t in q_tokens if t in c))
print(candidates.sort_values('rerank_overlap', ascending=False)[['doc_id', 'title', 'rerank_overlap']])
