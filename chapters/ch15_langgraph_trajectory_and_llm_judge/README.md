# Ch.15 결정론적 가드레일 · Trajectory · Pairwise LLM-as-a-Judge

> 읽기 전용 Cypher·PII 가드레일, Layer 3 라우팅 경로 일치율, Layer 4 Position-Swap Judge를 구현합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_deterministic_guardrails.py ~ 03_layer4_llm_as_a_judge.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `datas/eval/queries_5types.jsonl (기본 포함)`
- **시각화 실행:** `python chapters/ch15_langgraph_trajectory_and_llm_judge/04_visualize_demo.py`
- **산출물 파일:** [ch15_judge_heatmap.html](../../datas/viz/ch15_judge_heatmap.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch15_judge_heatmap.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
