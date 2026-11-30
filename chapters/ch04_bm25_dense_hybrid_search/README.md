# Ch.04 Sparse(BM25) + Dense 하이브리드 검색과 RRF

> 키워드 기반 BM25와 의미 기반 Dense 검색의 장단점을 비교하고 RRF(Reciprocal Rank Fusion)로 결합합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_indexing_bm25.py ~ 03_rrf_hybrid_fusion.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/raw/documents.csv & datas/eval/queries.csv (기본 포함)`
- **시각화 실행:** `python chapters/ch04_bm25_dense_hybrid_search/04_visualize_demo.py`
- **산출물 파일:** [ch04_rrf_bump_chart.html](../../datas/viz/ch04_rrf_bump_chart.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch04_rrf_bump_chart.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
