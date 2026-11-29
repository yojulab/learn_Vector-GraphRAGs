"""Ch.01 - 02: Docker 풀스택(PostgreSQL+AGE/pgvector, Neo4j, Ollama, LangFuse) 헬스체크."""

from __future__ import annotations

import socket
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402


def check_tcp(host: str, port: int, timeout: float = 1.5) -> bool:
    """Check if a TCP port is accepting connections."""
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def run_healthcheck() -> dict[str, bool]:
    """Probe core, neo4j, langfuse, and ollama endpoints."""
    neo4j_host = config.NEO4J_URI.replace("bolt://", "").split(":")[0]
    return {
        "postgres (5432)": check_tcp(config.POSTGRES_HOST, config.POSTGRES_PORT),
        "neo4j (7687)": check_tcp(neo4j_host, 7687),
        "langfuse (3000)": check_tcp("localhost", config.LANGFUSE_PORT),
        "ollama (11434)": check_tcp("localhost", 11434),
    }


if __name__ == "__main__":
    status = run_healthcheck()
    print("=== [Ch.01] Stack Healthcheck ===")
    for svc, ok in status.items():
        mark = "UP" if ok else "DOWN (optional unless profile active)"
        print(f" - {svc}: {mark}")
