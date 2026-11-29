# 4계층 검증 기준표 및 Judge 루브릭 (`EVALUATION_RUBRIC.md`)

## Layer 1. KG & 인덱스 무결성 (Deterministic)
- 고아 노드 비율(Orphan Node Rate) = 0%
- 허용 온톨로지 외 관계 타입 비율 = 0%
- 벡터 인덱스 및 HNSW/IVFFlat 차원 일치 여부 확인

## Layer 2. 검색·생성·Cypher 정량 지표
- **Retrieval:** Precision@K, Recall@K, MRR
- **Generation:** Faithfulness (근거 충실성), Answer Relevance
- **Text2Cypher:** Syntax Validity Rate, Execution Success Rate, Read-Only Guardrail Pass Rate

## Layer 3. LangGraph Trajectory 검증
- 기대 라우팅 경로(`vector` / `graph` / `hybrid` / `abstain`)와 실제 실행 노드 시퀀스 일치율
- Self-Healing 루프 최대 재시도 횟수(`max_retries <= 3`) 준수 여부

## Layer 4. Pairwise A/B LLM-as-a-Judge (위치 편향 제거)
- 동일 질의에 대해 `(A=v1, B=v3)`와 `(A=v3, B=v1)` **Position Swap** 2회 평가 후 일관된 승자만 인정
- 평가 기준: 정확성(40%) · 근거 충실성(30%) · 완결성(20%) · 간결성(10%)
