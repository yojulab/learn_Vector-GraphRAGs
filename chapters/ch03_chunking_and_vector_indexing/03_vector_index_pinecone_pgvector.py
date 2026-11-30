"""Ch.03 - 03: pgvector / Pinecone 인덱스 연동 (Docker PostgreSQL 기반)."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import psycopg2

try:
    conn = psycopg2.connect(host=config.POSTGRES_HOST, port=config.POSTGRES_PORT, user=config.POSTGRES_USER, password=config.POSTGRES_PASSWORD, dbname=config.POSTGRES_DB)
    with conn.cursor() as cur:
        cur.execute("SELECT extname FROM pg_extension WHERE extname IN ('vector', 'age');")
        print('Installed PostgreSQL extensions:', [r[0] for r in cur.fetchall()])
    conn.close()
except Exception as e:
    print('PostgreSQL connection skipped/offline:', e)
print('Optional Pinecone key configured:', bool(config.PINECONE_API_KEY))
