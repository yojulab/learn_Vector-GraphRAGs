-- PostgreSQL 확장 초기화: Apache AGE + (선택) pgvector
CREATE EXTENSION IF NOT EXISTS age;
LOAD 'age';

DO $$
BEGIN
    IF EXISTS (SELECT 1 FROM pg_available_extensions WHERE name = 'vector') THEN
        CREATE EXTENSION IF NOT EXISTS vector;
        RAISE NOTICE 'pgvector extension enabled.';
    ELSE
        RAISE NOTICE 'pgvector extension is not bundled in this image; skipping (ch12 float8[] cosine_similarity remains active).';
    END IF;
END
$$;

-- 접속 시 ag_catalog를 기본 search_path에 포함
DO $$
BEGIN
    EXECUTE format(
        'ALTER DATABASE %I SET search_path = ag_catalog, "$user", public',
        current_database()
    );
END
$$;
