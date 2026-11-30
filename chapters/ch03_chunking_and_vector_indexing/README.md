# Ch.03 청킹 전략과 벡터 인덱스 (KNN · ANN · HNSW)

> 청킹 크기/오버랩에 따른 검색 품질 변화와 Pinecone 및 pgvector 인덱스 구축을 실습합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_chunking_strategies.py ~ 03_vector_index_pinecone_pgvector.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/raw/documents.csv (기본 포함)`
- **시각화 실행:** `python chapters/ch03_chunking_and_vector_indexing/04_visualize_demo.py`
- **산출물 파일:** [ch03_chunk_boundaries.html](../../datas/viz/ch03_chunk_boundaries.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch03_chunk_boundaries.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
