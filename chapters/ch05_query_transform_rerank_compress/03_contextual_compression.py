"""Ch.05 - 03: Contextual Compression (원본 vs 압축 문서 토큰 절감 비교)."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd

raw_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
comp_df = pd.read_csv(config.PROCESSED_DATAS_DIR / 'compressed_documents.csv')
merged = raw_df.merge(comp_df, on='doc_id', suffixes=('_raw', '_comp'))
merged['raw_len'] = merged['content_raw'].str.len()
merged['comp_len'] = merged['content_comp'].str.len()
merged['reduction_pct'] = (1 - merged['comp_len'] / merged['raw_len']) * 100
print(merged[['doc_id', 'raw_len', 'comp_len', 'reduction_pct']].head())
print(f"평균 문자 수 절감률: {merged['reduction_pct'].mean():.2f}%")
