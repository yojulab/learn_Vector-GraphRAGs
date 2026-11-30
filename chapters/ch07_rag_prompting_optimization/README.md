# Ch.07 RAG 프롬프트 최적화 및 근거 인용(Citation)

> CoT, Few-shot, Self-Consistency, ToT 및 [chunk_id] 기반 근거 인용으로 할루시네이션을 억제합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_cot_and_fewshot.py ~ 03_citation_grounding.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/raw/raw_data_v3.json 및 .env.local (AI_PROVIDER 설정)`
- **시각화 실행:** `python chapters/ch07_rag_prompting_optimization/04_visualize_demo.py`
- **산출물 파일:** [ch07_citation_grounding.html](../../datas/viz/ch07_citation_grounding.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch07_citation_grounding.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
