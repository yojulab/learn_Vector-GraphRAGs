"""Ch.01 - 02: Docker 풀스택(PostgreSQL+AGE/pgvector, Neo4j, Ollama, LangFuse) 헬스체크."""

from __future__ import annotations

import socket
import sys
from pathlib import Path

from urllib.parse import urlparse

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


def _host_port_from_url(url: str, default_host: str, default_port: int) -> tuple[str, int]:
    parsed = urlparse(url)
    return (parsed.hostname or default_host, parsed.port or default_port)


def run_healthcheck() -> dict[str, bool]:
    """Probe core, neo4j, langfuse, and ollama endpoints."""
    neo4j_host, neo4j_port = _host_port_from_url(config.NEO4J_URI, "localhost", 7687)
    lf_host, lf_port = _host_port_from_url(config.LANGFUSE_HOST, "localhost", config.LANGFUSE_PORT)
    ol_host, ol_port = _host_port_from_url(config.MODEL_API_URL, "localhost", 11434)
    return {
        f"postgres ({config.POSTGRES_HOST}:{config.POSTGRES_PORT})": check_tcp(config.POSTGRES_HOST, config.POSTGRES_PORT),
        f"neo4j ({neo4j_host}:{neo4j_port})": check_tcp(neo4j_host, neo4j_port),
        f"langfuse ({lf_host}:{lf_port})": check_tcp(lf_host, lf_port),
        f"ollama ({ol_host}:{ol_port})": check_tcp(ol_host, ol_port),
    }


if __name__ == "__main__":
    status = run_healthcheck()
    print("=== [Ch.01] Stack Healthcheck ===")
    for svc, ok in status.items():
        mark = "UP" if ok else "DOWN (optional unless profile active)"
        print(f" - {svc}: {mark}")
