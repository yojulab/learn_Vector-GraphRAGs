"""Ch.04 - 01: Sparse 검색(BM25) 인덱싱 기초."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

from rank_bm25 import BM25Okapi

corpus = [
    '카마도 탄지로는 물의 호흡을 사용한다.',
    '우로코다키 사콘지는 탄지로의 스승이다.',
    '키부츠지 무잔은 도깨비의 시조다.',
]
tokenized = [doc.split() for doc in corpus]
bm25 = BM25Okapi(tokenized)
scores = bm25.get_scores('물의 호흡 스승'.split())
print('BM25 Scores:', scores)
