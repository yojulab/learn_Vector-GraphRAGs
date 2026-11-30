"""Ch.04 - 03: BM25 + Dense RRF(Reciprocal Rank Fusion) 하이브리드 검색."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd
from rank_bm25 import BM25Okapi
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
queries_df = pd.read_csv(config.EVAL_DATAS_DIR / 'queries.csv')

bm25 = BM25Okapi([c.split() for c in docs_df['content']])
vec = TfidfVectorizer().fit(docs_df['content'])
dense_mat = vec.transform(docs_df['content'])

def rrf_search(query, k=60, top_n=3):
    bm_scores = bm25.get_scores(query.split())
    bm_rank = {docs_df.iloc[i]['doc_id']: r+1 for r, i in enumerate(bm_scores.argsort()[::-1])}
    dn_scores = cosine_similarity(vec.transform([query]), dense_mat).flatten()
    dn_rank = {docs_df.iloc[i]['doc_id']: r+1 for r, i in enumerate(dn_scores.argsort()[::-1])}
    fused = {d: 1/(k+bm_rank[d]) + 1/(k+dn_rank[d]) for d in docs_df['doc_id']}
    return sorted(fused.items(), key=lambda x: x[1], reverse=True)[:top_n]

q = queries_df.iloc[0]['query_text']
print('Query:', q)
print('RRF Top-3:', rrf_search(q))
