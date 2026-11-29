# Ch.14 EDD 5종 Golden Dataset & Layer 1~2 정량 평가

> 5종 질의 세트(사실·필터·멀티홉·집계·답변불가)와 Layer 1(KG 무결성), Layer 2(RAG/Cypher)를 평가합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_build_golden_dataset.py ~ 03_layer2_rag_and_cypher_eval.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 (Verify)
- 각 Python 스크립트 또는 노트북 셀을 순서대로 실행하여 정상 동작 및 출력을 확인합니다.

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
