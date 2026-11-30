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

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `python chapters/ch14_edd_golden_dataset_and_rag_metrics/01_build_golden_dataset.py`
- **시각화 실행:** `python chapters/ch14_edd_golden_dataset_and_rag_metrics/04_visualize_demo.py`
- **산출물 파일:** [ch14_edd_gauges.html](../../datas/viz/ch14_edd_gauges.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch14_edd_gauges.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
