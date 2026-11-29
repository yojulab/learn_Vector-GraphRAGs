-- PostgreSQL 확장 초기화: pgvector + Apache AGE
CREATE EXTENSION IF NOT EXISTS age;
LOAD 'age';

DO $$
BEGIN
    CREATE EXTENSION IF NOT EXISTS vector;
EXCEPTION
    WHEN undefined_file THEN
        RAISE NOTICE 'pgvector extension binary is not installed in this image; skipping vector extension.';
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
