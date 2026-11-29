# 아키텍처 의사결정 매트릭스 (`ARCHITECTURE_DECISION.md`)

| 평가 기준 | v1 Naive VectorRAG | v2 Metadata + CRAG | v3 Neo4j Hybrid GraphRAG | v4 Apache AGE + pgvector |
| :--- | :--- | :--- | :--- | :--- |
| **단일 사실 질의** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **다중 조건 필터** | ⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **2~3홉 관계 추론** | ⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **전역 집계(Count/Top-N)** | ❌ 불가 | ❌ 제한적 | ⭐⭐⭐⭐⭐ (Cypher) | ⭐⭐⭐⭐⭐ (Cypher+SQL) |
| **인프라 운영 복잡도** | 매우 낮음 | 낮음 | 중간 (별도 GraphDB) | 낮음 (기존 PostgreSQL 통합) |
| **추천 도입 시나리오** | FAQ, 단순 문서 검색 | 상품/카탈로그 필터 검색 | 복잡한 지식그래프·시각화 중심 | **기존 RDB 자산 활용·트랜잭션 일관성 필수** |
