"""Centralized configuration loader (Single Source of Truth) for learn_Vector-GraphRAGs."""

from __future__ import annotations

import os
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    def load_dotenv(*args, **kwargs):  # type: ignore[misc]
        return False

BASE_DIR = Path(__file__).resolve().parent
DATAS_DIR = BASE_DIR / "datas"
RAW_DATAS_DIR = DATAS_DIR / "raw"
PROCESSED_DATAS_DIR = DATAS_DIR / "processed"
EVAL_DATAS_DIR = DATAS_DIR / "eval"
VIZ_DIR = DATAS_DIR / "viz"
DOCS_DIR = BASE_DIR / "docs"
CHAPTERS_DIR = BASE_DIR / "chapters"

LOCAL_ENV = BASE_DIR / ".env.local"
LOCAL_ENV_EXAMPLE = BASE_DIR / ".env.local.example"
ROOT_ENV = BASE_DIR / ".env"
DOCKER_ENV = BASE_DIR / "dockers" / ".env"
DOCKER_ENV_TEMPLATE = BASE_DIR / "dockers" / ".env.docker"

ACTIVE_ENV_FILE = "process_env"
for _candidate in (LOCAL_ENV, ROOT_ENV, DOCKER_ENV, LOCAL_ENV_EXAMPLE, DOCKER_ENV_TEMPLATE):
    if _candidate.exists():
        # override=False preserves container-injected environment variables (e.g. Docker Compose env_file)
        load_dotenv(dotenv_path=_candidate, override=False)
        if ACTIVE_ENV_FILE == "process_env":
            ACTIVE_ENV_FILE = str(_candidate.name)


# ============================================================
# Project & Infrastructure Settings
# ============================================================
PROJECT_NAME = os.getenv("PROJECT_NAME", "learn_vector_graphrags")
COMPOSE_PROFILES = os.getenv("COMPOSE_PROFILES", "core")

# PostgreSQL + pgvector + Apache AGE (Core & Track B)
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
POSTGRES_USER = os.getenv("POSTGRES_USER", "admin")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "admin123")
POSTGRES_DB = os.getenv("POSTGRES_DB", "db_graphrag_agent")
AGE_GRAPH_NAME = os.getenv("AGE_GRAPH_NAME", "demon_slayer")

# Neo4j (Track A)
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "admin123")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")

# ============================================================
# Unified Any-AI Provider Settings (.env.local SSOT)
# ============================================================
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").strip().lower()
MODEL_API_URL = os.getenv("MODEL_API_URL", "http://localhost:11434/v1")
AI_BASE_URL = os.getenv("AI_BASE_URL", MODEL_API_URL)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "ollama")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
AI_API_KEY = os.getenv("AI_API_KEY", "") or {
    "anthropic": ANTHROPIC_API_KEY,
    "gemini": GEMINI_API_KEY,
}.get(AI_PROVIDER, OPENAI_API_KEY)

LLM_MODEL = os.getenv("LLM_MODEL", "sam860/exaone-4.0:1.2b-thinking-Q8_0")
EMBEDDING_PROVIDER = os.getenv("EMBEDDING_PROVIDER", AI_PROVIDER).strip().lower()
EMBEDDING_API_KEY = os.getenv("EMBEDDING_API_KEY", AI_API_KEY)
EMBEDDING_BASE_URL = os.getenv("EMBEDDING_BASE_URL", AI_BASE_URL)
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "bge-m3:567m")
EMBEDDING_DIMENSION = int(os.getenv("EMBEDDING_DIMENSION", "1024"))
AI_FALLBACK_OFFLINE = os.getenv("AI_FALLBACK_OFFLINE", "true").lower() in ("true", "1", "t", "yes")

# Optional External API Keys
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY", "")
COHERE_API_KEY = os.getenv("COHERE_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")

# Hybrid Retrieval & GraphRAG Settings
USE_HYBRID_RETRIEVAL = os.getenv("USE_HYBRID_RETRIEVAL", "true").lower() in ("true", "1", "t", "yes")
VECTOR_TOP_K = int(os.getenv("VECTOR_TOP_K", "5"))
GRAPH_EXPANSION_DEPTH = int(os.getenv("GRAPH_EXPANSION_DEPTH", "2"))

VECTOR_INDEX_NODE = os.getenv("VECTOR_INDEX_NODE", "entity_embeddings")
VECTOR_INDEX_RELATIONSHIP_PREFIX = os.getenv("VECTOR_INDEX_RELATIONSHIP_PREFIX", "rel_embeddings")

_default_rel_types = (
    "FIGHTS,PROTECTS,TRAINS,TRAINS_WITH,KNOWS,FAMILY_OF,SIBLING_OF,ALLY_OF,ENEMY_OF,"
    "DEFEATS,SAVES,RESCUES,MEETS,ENCOUNTERS,GUIDES,ATTACKS,DEFENDS,TRANSFORMS,"
    "JOINS,SUPPORTS,REUNITES_WITH,BATTLES,HEALS,TEACHES"
)
RELATIONSHIP_TYPES = [
    r.strip()
    for r in os.getenv("RELATIONSHIP_TYPES", _default_rel_types).split(",")
    if r.strip()
]
NODE_LABELS = [
    lbl.strip()
    for lbl in os.getenv("NODE_LABELS", "인간,도깨비,기술,장소,사건").split(",")
    if lbl.strip()
]

# LangFuse LLM Observability & Tracing
LANGFUSE_HOST = os.getenv("LANGFUSE_HOST", "http://localhost:3000")
LANGFUSE_PUBLIC_KEY = os.getenv("LANGFUSE_PUBLIC_KEY", "pk-lf-graphrag-agent-public")
LANGFUSE_SECRET_KEY = os.getenv("LANGFUSE_SECRET_KEY", "sk-lf-graphrag-agent-secret")
LANGFUSE_DB_NAME = os.getenv("LANGFUSE_DB_NAME", "db_langfuse")
LANGFUSE_PORT = int(os.getenv("LANGFUSE_PORT", "3000"))


def get_postgres_dsn() -> str:
    """Return standard PostgreSQL connection URI."""
    return (
        f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )
