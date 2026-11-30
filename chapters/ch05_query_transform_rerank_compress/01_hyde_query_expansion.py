"""Ch.05 - 01: HyDE(Hypothetical Document Embeddings) 쿼리 확장 실험."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

docs_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
query = '한라산과 올레길 여행'
hyde_doc = '제주도 대표 관광지 한라산 등반 성산 일출봉 올레길 트레킹 해변 활동 흑돼지'

vec = TfidfVectorizer().fit(docs_df['content'])
X = vec.transform(docs_df['content'])
sim_raw = cosine_similarity(vec.transform([query]), X).flatten()
sim_hyde = cosine_similarity(vec.transform([hyde_doc]), X).flatten()
print('Raw top doc:', docs_df.iloc[sim_raw.argmax()]['doc_id'], round(float(sim_raw.max()), 4))
print('HyDE top doc:', docs_df.iloc[sim_hyde.argmax()]['doc_id'], round(float(sim_hyde.max()), 4))
