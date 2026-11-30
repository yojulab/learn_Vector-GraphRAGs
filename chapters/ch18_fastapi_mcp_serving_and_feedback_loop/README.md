# Ch.18 FastAPI · MCP GraphDB 서빙 및 피드백 환류 루프

> FastAPI 에이전트 API와 MCP 서버로 GraphDB를 서빙하고 사용자 피드백을 Golden Set으로 환류합니다.

---

## 1. 문제 제기 (Why)
- 실무 RAG 및 GraphRAG 파이프라인에서 이 챕터가 해결하는 핵심 병목과 설계 동기를 정의합니다.

## 2. 핵심 원리 (Concept)
- 관련 문서: [`docs/ARCHITECTURE_DECISION.md`](../../docs/ARCHITECTURE_DECISION.md), [`docs/EVALUATION_RUBRIC.md`](../../docs/EVALUATION_RUBRIC.md)

## 3. 실습 구현 (Hands-on)
- 주요 실습 파일: `01_fastapi_agent_server.py ~ 03_online_feedback_to_golden.py`
- 실행 전 루트 `.env` 또는 `dockers/.env.docker` 설정을 확인하세요.

## 4. 검증 결과 및 시각화 (Verify & Visualization)
- **데모 데이터 준비:** `python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test`
- **시각화 실행:** `python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/04_visualize_demo.py`
- **산출물 파일:** [ch18_serving_dashboard.html](../../datas/viz/ch18_serving_dashboard.html) · [GitHub Live Preview](https://htmlpreview.github.io/?https://github.com/yojulab/learn_Vector-GraphRAGs/blob/develop/datas/viz/ch18_serving_dashboard.html)

## 5. 실무 팁 (Production Tip)
- 16GB RAM 환경에서는 `dockers/run.sh --profile ...`로 필요한 DB 컨테이너만 선택 기동해 리소스를 절약하세요.
