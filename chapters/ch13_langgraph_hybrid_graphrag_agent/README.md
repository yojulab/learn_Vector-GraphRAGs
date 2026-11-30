# Ch.13 LangGraph Hybrid GraphRAG 에이전트 & Self-Healing Cypher

> 질문 의도에 따라 Vector/Graph/Hybrid를 동적 라우팅하고 Cypher 오류를 자가 수정합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_router_and_self_healing_cypher.py ~ 03_hybrid_agent_age_v4.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `Ch.11(01_ingest_neo4j.py) + Ch.12(01_ingest_age.py) 실행 완료 필요`
- **시각화 실행:** `python chapters/ch13_langgraph_hybrid_graphrag_agent/04_visualize_demo.py`
- **산출물 파일:** [ch13_hybrid_router.html](../../datas/viz/ch13_hybrid_router.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch13_hybrid_router.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
