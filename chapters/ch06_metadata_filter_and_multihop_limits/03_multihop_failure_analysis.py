"""Ch.06 - 03: 멀티홉(Multi-hop) 질의 실패 실험 & GraphRAG 도입 당위성."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd

meta_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents_meta.csv')
mh_df = pd.read_csv(config.EVAL_DATAS_DIR / 'queries_multihop.csv')
print('Multihop Queries:', len(mh_df))
q = mh_df.iloc[0]
print('Query:', q['query_text'])
print('Hop1 expected:', q['hop1_relevant_ids'])
print('Hop2 expected (단일 벡터 유사도로 1회 검색 시 누락 발생):', q['hop2_relevant_ids'])
