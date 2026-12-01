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
        ["1. Apache AGE Graph", f"cypher('{config.AGE_GRAPH_NAME}', $$ MATCH (a)-[r]->(b) ... $$)", "단일 PostgreSQL 내부에서 openCypher 1~2홉 관계 탐색"],
        ["2. PostgreSQL Vector Table", f"{config.AGE_GRAPH_NAME}_node_embeddings (float8[])", "관계형 메타데이터 + 임베딩 벡터를 동일 트랜잭션에 보관"],
        ["3. In-DB Cosine UDF", "cosine_similarity(embedding, query_vec)", "별도 VectorDB 없이 SQL 단일 쿼리로 유사도 정렬"],
    ]
    visualizer.render_cli_table("Ch.12 Apache AGE + PostgreSQL 3-Tier Unified Engine", ["Layer", "Object / Query", "Role"], rows)

    table_html = "".join(
        f"<tr><td><b>{html.escape(r[0])}</b></td><td><code>{html.escape(r[1])}</code></td><td>{html.escape(r[2])}</td></tr>"
        for r in rows
    )
    hybrid_sql = f"""-- 단일 PostgreSQL에서 Vector 유사도 + openCypher 그래프 관계를 함께 조회
SELECT n.node_name, n.node_label,
       cosine_similarity(n.embedding, $1::float8[]) AS sim_score
FROM {config.AGE_GRAPH_NAME}_node_embeddings AS n
WHERE n.node_name IN (
  SELECT target_name FROM cypher('{config.AGE_GRAPH_NAME}', $$
    MATCH (a:인간 {{name: '카마도 탄지로'}})-[r:PROTECTS|ALLY_OF]-(b)
    RETURN b.name
  $$) AS (target_name agtype)
)
ORDER BY sim_score DESC
LIMIT 5;"""

    body = f"""
  <div class="callout">
    <b>💡 왜 Track B (PostgreSQL + Apache AGE)를 배우는가?</b>
    이미 PostgreSQL을 운영 중인 엔터프라이즈 조직은 별도의 전용 GraphDB·VectorDB를 추가 도입하지 않고도
    <b>기존 RDB 트랜잭션·백업·권한 체계 안에서 GraphRAG(v4)를 즉시 통합 운영</b>할 수 있습니다.
  </div>
  <div class="grid-2">
    <div class="card">
      <h3><span class="badge">Track A · Neo4j 5 (v3)</span></h3>
      <p>• 전용 GraphDB + 26개 HNSW 네이티브 벡터 인덱스<br>
      • 깊은 멀티홉 탐색 · 시각적 스키마 분석에 강점<br>
      • 평균 벤치마크 점수: <b class="ok">0.910</b></p>
    </div>
    <div class="card">
      <h3><span class="badge badge-ok">Track B · PostgreSQL Apache AGE (v4)</span></h3>
      <p>• 단일 RDB 인스턴스에서 SQL + openCypher + Vector 통합<br>
      • 인프라 운영 복잡도 최소화 · ACID 트랜잭션 일치<br>
      • 평균 벤치마크 점수: <b class="ok">0.894</b></p>
    </div>
  </div>
  <div class="card">
    <h3>3-Tier 단일 PostgreSQL 통합 엔진 구조</h3>
    <table>
      <thead><tr><th>계층</th><th>SQL / openCypher 객체</th><th>역할</th></tr></thead>
      <tbody>{table_html}</tbody>
    </table>
  </div>
  <div class="card">
    <h3>실전 In-DB 하이브리드 SQL + openCypher 쿼리 예시</h3>
    <pre>{html.escape(hybrid_sql)}</pre>
  </div>"""
    out = visualizer.save_html_card(
        "ch12_age_unified.html",
        "Ch.12 Track B: 단일 PostgreSQL + Apache AGE 통합 GraphRAG 구조",
        body,
        subtitle="별도 GraphDB/VectorDB 없이 PostgreSQL 하나로 관계 탐색과 벡터 검색을 결합하는 원리",
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
