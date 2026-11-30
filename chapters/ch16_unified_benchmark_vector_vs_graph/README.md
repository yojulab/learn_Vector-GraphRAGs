# Ch.16 동일 예제 통합 벤치마크 (v1 ~ v4) 및 의사결정 가이드

> v1~v4 아키텍처의 정확도·충실성·비용·지연시간 스코어카드를 산출하고 선정 기준을 정리합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_run_v1_to_v4_benchmark.py ~ 03_cost_latency_tradeoff.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `python chapters/ch16_unified_benchmark_vector_vs_graph/01_run_v1_to_v4_benchmark.py`
- **시각화 실행:** `python chapters/ch16_unified_benchmark_vector_vs_graph/04_visualize_demo.py`
- **산출물 파일:** [ch16_v1_to_v4_scorecard.html](../../datas/viz/ch16_v1_to_v4_scorecard.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch16_v1_to_v4_scorecard.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
