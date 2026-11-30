# Ch.05 쿼리 변환(HyDE) · Rerank · 문맥 압축

> HyDE 가상 문서 확장, Cross-Encoder/Cohere Rerank, Contextual Compression으로 정밀도를 높입니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_hyde_query_expansion.py ~ 03_contextual_compression.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/raw/documents.csv & datas/processed/compressed_documents.csv (기본 포함)`
- **시각화 실행:** `python chapters/ch05_query_transform_rerank_compress/04_visualize_demo.py`
- **산출물 파일:** [ch05_compression_chart.html](../../datas/viz/ch05_compression_chart.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch05_compression_chart.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
