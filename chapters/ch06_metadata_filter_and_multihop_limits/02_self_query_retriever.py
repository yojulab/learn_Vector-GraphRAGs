"""Ch.06 - 02: Self-Query 구조화 필터 추출 및 검색 (queries_meta.csv 기반)."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import re
import pandas as pd

meta_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents_meta.csv')
q_df = pd.read_csv(config.EVAL_DATAS_DIR / 'queries_meta.csv')

def self_query_filter(query: str):
    m = re.search(r'저자\s+([가-힣]+)(?:의|이)', query)
    if m:
        author = m.group(1)
        return meta_df[meta_df['author'] == author]
    return meta_df

q0 = q_df.iloc[0]['query_text']
res = self_query_filter(q0)
print('Query:', q0)
print('Matched doc_ids:', res['doc_id'].tolist())
print('Ground truth:', q_df.iloc[0]['relevant_doc_ids'])
