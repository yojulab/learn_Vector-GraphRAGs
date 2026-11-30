"""Ch.03 - 01: 청킹 전략별 검색 품질 비교 (documents.csv 기반)."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter

docs_df = pd.read_csv(config.RAW_DATAS_DIR / 'documents.csv')
print('Loaded documents:', len(docs_df))

for size, overlap in [(80, 15), (150, 30)]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=size, chunk_overlap=overlap)
    chunks = splitter.create_documents(docs_df['content'].tolist(), metadatas=docs_df[['doc_id', 'title']].to_dict('records'))
    print(f'chunk_size={size}, overlap={overlap} -> {len(chunks)} chunks')
