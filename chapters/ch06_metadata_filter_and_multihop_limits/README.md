# Ch.06 메타데이터 필터링과 멀티홉 한계 실험

> Self-Query Retriever를 구현하고 멀티홉(Multi-hop) 질의에서 VectorRAG가 겪는 구조적 한계를 확인합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_indexing_with_metadata.py ~ 03_multihop_failure_analysis.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/raw/documents_meta.csv & datas/eval/queries_multihop.csv (기본 포함)`
- **시각화 실행:** `python chapters/ch06_metadata_filter_and_multihop_limits/04_visualize_demo.py`
- **산출물 파일:** [ch06_multihop_gap.html](../../datas/viz/ch06_multihop_gap.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch06_multihop_gap.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
