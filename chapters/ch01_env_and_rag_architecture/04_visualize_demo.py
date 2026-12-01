"""Ch.01 시각화: 컨테이너 스택 & Any-AI Provider 연결 상태 매트릭스 (수강생 이해용 고도화)."""

from __future__ import annotations

import html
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
    pg_up = _tcp_up(config.POSTGRES_HOST, config.POSTGRES_PORT)
    neo_up = _tcp_up(config.NEO4J_URI.replace("bolt://", "").split(":")[0], 7687)
    lf_up = _tcp_up("localhost", config.LANGFUSE_PORT)

    rows = [
        ["AI Provider", f"{provider.provider_name} ({provider.model})", "READY", config.ACTIVE_ENV_FILE],
        ["PostgreSQL + AGE", f"{config.POSTGRES_HOST}:{config.POSTGRES_PORT}", "UP" if pg_up else "STANDBY", config.POSTGRES_DB],
        ["Neo4j 5 + APOC", config.NEO4J_URI, "UP" if neo_up else "STANDBY", config.NEO4J_DATABASE],
        ["LangFuse v2", config.LANGFUSE_HOST, "UP" if lf_up else "OPTIONAL", config.LANGFUSE_DB_NAME],
    ]
    visualizer.render_cli_table("Ch.01 Stack & AI Provider Matrix", ["Component", "Endpoint / Model", "Status", "Target"], rows)

    kpi_html = f"""
  <div class="callout">
    <b>💡 수강생 핵심 이해 포인트:</b> 모든 챕터(Ch.01~18)는 <code>.env.local</code> 설정과 <code>BaseAIProvider</code> 인터페이스를 공유합니다.
    AI 공급자(Ollama · OpenAI · Claude · Gemini)나 DB(PostgreSQL AGE · Neo4j)를 교체해도 <b>실습 파이썬 코드는 1줄도 수정할 필요가 없습니다.</b>
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div class="k-label">Active AI Provider</div><div class="k-val">{html.escape(provider.provider_name)}</div><div class="k-sub">{html.escape(provider.model)}</div></div>
    <div class="kpi"><div class="k-label">Track B (RDB + Graph)</div><div class="k-val">PostgreSQL + AGE</div><div class="k-sub">Profile: core ({'UP' if pg_up else 'STANDBY'})</div></div>
    <div class="kpi"><div class="k-label">Track A (GraphDB)</div><div class="k-val">Neo4j 5 + APOC</div><div class="k-sub">Profile: neo4j ({'UP' if neo_up else 'STANDBY'})</div></div>
    <div class="kpi"><div class="k-label">LLMOps 관측성</div><div class="k-val">LangFuse v2</div><div class="k-sub">Profile: obs ({'UP' if lf_up else 'OPTIONAL'})</div></div>
  </div>
  <div class="card">
    <h3>Docker Compose 프로파일별 역할 (16GB RAM 최적화)</h3>
    <table>
      <thead><tr><th>프로파일</th><th>구성 서비스</th><th>실습 챕터</th><th>핵심 역할</th></tr></thead>
      <tbody>
        <tr><td><code>--profile core</code></td><td>PostgreSQL 16 + Apache AGE</td><td>Ch.01~09, 12, 13</td><td>벡터 임베딩 테이블 + In-DB openCypher 그래프 통합</td></tr>
        <tr><td><code>--profile neo4j</code></td><td>Neo4j 5 + APOC</td><td>Ch.11, 13, 14, 18</td><td>전용 GraphDB + 26개 HNSW 벡터 인덱스</td></tr>
        <tr><td><code>--profile obs</code></td><td>LangFuse v2</td><td>Ch.17</td><td>LLM 트레이싱 · 실험 데이터셋 · 회귀 비교</td></tr>
        <tr><td><code>--profile app</code></td><td>Python 3.12 앱 컨테이너</td><td>전 챕터 (Ch.01~18)</td><td>로컬 의존성 충돌 없이 즉시 실습 실행</td></tr>
      </tbody>
    </table>
  </div>"""

    mermaid = """flowchart LR
  ENV[".env.local (AI_PROVIDER)"] --> AI["BaseAIProvider (Any-AI)"]
  AI --> APP["Chapters 01~18 (.py)"]
  APP --> PG["PostgreSQL + Apache AGE (Track B · v4)"]
  APP --> NEO["Neo4j 5 + APOC (Track A · v3)"]
  APP --> LF["LangFuse Observability (Ch.17)"]"""
    out = visualizer.save_mermaid_html(
        "ch01_stack_matrix.html",
        "Ch.01 아키텍처 & Docker 프로파일 · Any-AI 연결 매트릭스",
        mermaid,
        f"Active env: {config.ACTIVE_ENV_FILE} | Provider: {provider.provider_name} ({provider.model})",
        extra_html=kpi_html,
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
