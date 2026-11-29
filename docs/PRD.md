# PRD: RAG · LangGraph · GraphRAG 실무 과정 및 출판용 통합 프로젝트

## 1. 목적 및 배경
- **과정/도서 목표:** 단어·문장 벡터화의 수학적·공학적 원리부터 LangGraph 기반 Agentic VectorRAG, Labeled Property Graph(LPG) 기반 Dual-Track GraphRAG(Neo4j / Apache AGE), 4계층 평가(EDD), 프로덕션 서빙(FastAPI · MCP · LangFuse)까지 일관된 동일 예제로 관통합니다.
- **타깃 독자 페르소나:**
  1. Naive RAG의 멀티홉·집계 검색 한계를 실무적으로 돌파하려는 AI 엔지니어
  2. 기존 RDB(PostgreSQL) 환경에 GraphRAG를 도입할지 Neo4j를 별도 도입할지 의사결정해야 하는 아키텍트
  3. 강의 교안과 출판 원고를 단일 레포지토리에서 관리하려는 강사 및 저자

## 2. 핵심 차별화 포인트
1. **동일 예제 정량 비교 (v1 ~ v4):** 동일한 원천 데이터(`datas/raw/raw_data.json`)와 동일한 5종 질의 세트(`datas/eval/queries_5types.jsonl`)로 v1~v4 아키텍처를 공정하게 대결시킵니다.
2. **Dual-Track GraphDB:** Track A(Neo4j 5 + APOC)와 Track B(PostgreSQL + Apache AGE + pgvector)를 모두 구현해 인프라 제약에 따른 현실적 선택지를 제공합니다.
3. **평가 주도 개발 (EDD):** Layer 1(KG 무결성) → Layer 2(RAG/Cypher 정확도) → Layer 3(LangGraph Trajectory) → Layer 4(Pairwise LLM-as-a-Judge) 4계층 자동 검증을 제공합니다.
