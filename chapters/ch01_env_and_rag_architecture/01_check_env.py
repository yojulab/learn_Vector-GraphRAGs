"""Ch.01 - 01: Python 환경, 필수 패키지 및 .env 설정 점검 스크립트."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import ai_provider  # noqa: E402
import config  # noqa: E402

REQUIRED_PACKAGES = [
    "dotenv",
    "openai",
    "langchain",
    "langgraph",
    "neo4j",
    "psycopg2",
    "fastapi",
    "numpy",
    "pandas",
]


def check_environment() -> dict[str, object]:
    """Check Python version, required packages, and key directories."""
    missing = []
    for pkg in REQUIRED_PACKAGES:
        try:
            importlib.import_module(pkg)
        except ImportError:
            missing.append(pkg)

    dirs_ok = {
        "datas/raw": config.RAW_DATAS_DIR.exists(),
        "datas/processed": config.PROCESSED_DATAS_DIR.exists(),
        "datas/eval": config.EVAL_DATAS_DIR.exists(),
        "docs": config.DOCS_DIR.exists(),
    }

    provider = ai_provider.get_ai_provider()
    emb_provider = ai_provider.get_embedding_provider()

    return {
        "python_version": sys.version.split()[0],
        "active_env_file": config.ACTIVE_ENV_FILE,
        "missing_packages": missing,
        "directories": dirs_ok,
        "ai_provider": provider.provider_name,
        "llm_model": provider.model,
        "embedding_provider": emb_provider.provider_name,
        "embedding_model": emb_provider.embedding_model,
        "postgres_dsn": f"{config.POSTGRES_HOST}:{config.POSTGRES_PORT}/{config.POSTGRES_DB}",
        "neo4j_uri": config.NEO4J_URI,
    }


if __name__ == "__main__":
    report = check_environment()
    print("=== [Ch.01] Environment Check ===")
    for k, v in report.items():
        print(f" - {k}: {v}")
    if report["missing_packages"]:
        print(f"[WARN] Missing packages: {report['missing_packages']}")
        sys.exit(1)
    print("[OK] Environment check passed.")
