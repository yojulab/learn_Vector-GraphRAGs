"""Ch.06 - 01: 메타데이터(author, category) 포함 인덱싱 및 필터링."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd

meta_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents_meta.csv')
print('Columns:', list(meta_df.columns))
print(meta_df.groupby('category')['doc_id'].count())
print('저자 김민수 문서:', meta_df[meta_df['author'] == '김민수'][['doc_id', 'title', 'category']].to_dict('records'))
