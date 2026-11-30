"""Ch.03 - 02: KNN vs ANN vs TF-IDF/Dense 벡터 검색 비교."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import time
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
vec = TfidfVectorizer()
X = vec.fit_transform(docs_df['content'])
q_vec = vec.transform(['제주도 올레길 트레킹'])

t0 = time.perf_counter()
sims = cosine_similarity(q_vec, X).flatten()
top_idx = sims.argsort()[::-1][:3]
elapsed = (time.perf_counter() - t0) * 1000
print(f'Exact KNN Search ({elapsed:.2f} ms):')
for idx in top_idx:
    print(f" - {docs_df.iloc[idx]['doc_id']} ({docs_df.iloc[idx]['title']}): {sims[idx]:.4f}")
