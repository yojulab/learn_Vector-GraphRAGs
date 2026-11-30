"""Ch.01 시각화: 컨테이너 스택 & Any-AI Provider 연결 상태 매트릭스."""

from __future__ import annotations

import socket
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import ai_provider  # noqa: E402
import config  # noqa: E402
import visualizer  # noqa: E402


def _tcp_up(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=1.0):
            return True
    except OSError:
        return False


def main() -> Path:
    provider = ai_provider.get_ai_provider()
    rows = [
        ["AI Provider", f"{provider.provider_name} ({provider.model})", "READY", config.ACTIVE_ENV_FILE],
        ["PostgreSQL + AGE", f"{config.POSTGRES_HOST}:{config.POSTGRES_PORT}", "UP" if _tcp_up(config.POSTGRES_HOST, config.POSTGRES_PORT) else "DOWN", config.POSTGRES_DB],
        ["Neo4j 5", config.NEO4J_URI, "UP" if _tcp_up(config.NEO4J_URI.replace("bolt://", "").split(":")[0], 7687) else "DOWN", config.NEO4J_DATABASE],
        ["LangFuse", config.LANGFUSE_HOST, "UP" if _tcp_up("localhost", config.LANGFUSE_PORT) else "OPTIONAL", config.LANGFUSE_DB_NAME],
    ]
    visualizer.render_cli_table("Ch.01 Stack & AI Provider Matrix", ["Component", "Endpoint / Model", "Status", "Target"], rows)

    mermaid = """flowchart LR
  ENV[".env.local (AI_PROVIDER)"] --> AI["BaseAIProvider (Any-AI)"]
  AI --> APP["Chapters 01~18 (.py)"]
  APP --> PG["PostgreSQL + Apache AGE"]
  APP --> NEO["Neo4j 5 + APOC"]
  APP --> LF["LangFuse Observability"]"""
    out = visualizer.save_mermaid_html("ch01_stack_matrix.html", "Ch.01 아키텍처 & 스택 연결 매트릭스", mermaid, f"Active env: {config.ACTIVE_ENV_FILE} | Provider: {provider.provider_name}")
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
