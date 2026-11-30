"""
[Apache AGE Track Common] PostgreSQL 접속, AGE 로드, agtype 파서 및 SQL 헬퍼
(src/03_apache_age_track/common_age.py)
"""

import sys
import re
from pathlib import Path
from typing import List, Dict, Any, Optional
import psycopg2
from psycopg2.extras import RealDictCursor
import openai

BASE_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(BASE_DIR))
import ai_provider
import config

def get_age_connection():
    """PostgreSQL 연결 및 AGE 확장 로드"""
    conn = psycopg2.connect(
        host=config.POSTGRES_HOST,
        port=config.POSTGRES_PORT,
        user=config.POSTGRES_USER,
        password=config.POSTGRES_PASSWORD,
        dbname=config.POSTGRES_DB
    )
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute("LOAD 'age';")
        cur.execute('SET search_path = ag_catalog, "$user", public;')
    return conn

def escape_cypher_str(val: Any) -> str:
    """Cypher 쿼리 내 문자열 리터럴 안전 이스케이프"""
    if val is None:
        return ""
    s = str(val)
    return s.replace("\\", "\\\\").replace("'", "\\'").replace("\n", " ").replace("\r", " ")

def parse_agtype(val: Any) -> Any:
    """Apache AGE agtype 파싱 보조 함수"""
    if val is None:
        return None
    s = str(val)
    # agtype 숫자 접미사(::numeric, ::vertex 등) 정제
    s = re.sub(r'::\w+', '', s)
    return s

class AGEEmbedder:
    """BaseAIProvider를 통해 Any-AI 임베딩을 생성하는 Apache AGE용 임베더"""
    def __init__(self, model: str = config.EMBEDDING_MODEL):
        self.provider = ai_provider.get_embedding_provider(embedding_model=model)
        self.model = model

    def embed_query(self, text: str) -> List[float]:
        return self.provider.embed_query(text)

    def embed_documents(self, texts: List[str], batch_size: int = 50) -> List[List[float]]:
        all_embeddings: List[List[float]] = []
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            all_embeddings.extend(self.provider.embed(batch))
        return all_embeddings
