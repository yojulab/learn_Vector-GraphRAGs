# Ch.17 LangFuse 관측성 · CI 회귀 게이트 · Playwright E2E

> LangFuse 트레이싱, 품질 임계치 기반 CI 회귀 게이트, Playwright E2E 자동 검증을 구성합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_langfuse_dataset_experiment.py ~ 03_e2e_playwright_verify.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `python chapters/ch17_langfuse_observability_and_ci_regression/02_ci_regression_gate.py`
- **시각화 실행:** `python chapters/ch17_langfuse_observability_and_ci_regression/04_visualize_demo.py`
- **산출물 파일:** [ch17_ci_gate_waterfall.html](../../datas/viz/ch17_ci_gate_waterfall.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch17_ci_gate_waterfall.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
