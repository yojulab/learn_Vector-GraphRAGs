"""Ch.12 시각화: Track B Apache AGE + PostgreSQL 통합 뷰 (openCypher + In-DB Vector)."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    rows = [
        ["Apache AGE Graph", f"cypher('{config.AGE_GRAPH_NAME}', $$ MATCH (a)-[r]->(b) ... $$)", "그래프 관계 1~2홉 탐색"],
        ["PostgreSQL Vector Table", f"{config.AGE_GRAPH_NAME}_node_embeddings (float8[])", "관계형 메타데이터 + 벡터 저장"],
        ["In-DB Cosine UDF", "cosine_similarity(embedding, query_vec)", "외부 VectorDB 없이 SQL 단일 정렬"],
    ]
    visualizer.render_cli_table("Ch.12 Apache AGE + PostgreSQL 3-Tier Unified Engine", ["Layer", "Object / Query", "Role"], rows)
    table_html = "".join(f"<tr><td><b>{html.escape(r[0])}</b></td><td><code>{html.escape(r[1])}</code></td><td>{html.escape(r[2])}</td></tr>" for r in rows)
    body = f'<div class="card"><table><tr><th>계층</th><th>SQL / openCypher 객체</th><th>역할</th></tr>{table_html}</table></div>'
    out = visualizer.save_html_card("ch12_age_unified.html", "Ch.12 Track B: 단일 PostgreSQL 인디비 GraphRAG 구조", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
