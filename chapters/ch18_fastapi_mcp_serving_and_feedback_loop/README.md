# Ch.18 FastAPI · Read-Only MCP 서빙 & 온라인 피드백 환류 루프 (`chapters/ch18_fastapi_mcp_serving_and_feedback_loop`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_fastapi_agent_server.py`로 Neo4j(v3) · Apache AGE(v4) 듀얼 트랙을 통합 제공하는 FastAPI 서빙 API를 구성한다.
- **학습 목표 2**: `02_mcp_graphdb_server.py`(`assert_read_only`)로 `check_all_dbs_status`, `inspect_neo4j_graph`, `query_neo4j_cypher` 등 Read-Only Stdio MCP 도구 6종을 검증한다.
- **학습 목표 3**: `03_online_feedback_to_golden.py`(`append_feedback_candidate`)로 사용자 교정 답변을 `datas/eval/feedback_candidates.jsonl`에 수집해 다음 EDD 사이클로 환류한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 6 · LLMOps · FastAPI · MCP 서빙 (Ch.17~18)** | `chapters/ch18_fastapi_mcp_serving_and_feedback_loop/` | Track A/B 통합 REST API, Read-Only MCP 6종 도구 격리, 사용자 오답 피드백의 Golden Set 자동 환류 | `FastAPI · MCP · Closed-Loop` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    API["01_fastapi_agent_server.py (Track A/B REST)"] --> DB["Neo4j(v3) / Apache AGE(v4)"]
    MCP["02_mcp_graphdb_server.py (assert_read_only MCP)"] --> DB
    API --> FB["03_online_feedback_to_golden.py -> feedback_candidates.jsonl"]
    FB -. "Golden Dataset 편입 -> Ch.17 CI Gate" .-> VIZ["04_visualize_demo.py -> ch18_serving_dashboard.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch18_fastapi_mcp_serving_and_feedback_loop/
├── README.md                          # 단원 안내서
├── 01_fastapi_agent_server.py         # QueryRequest, ScrapeRequest: Dual-Track FastAPI 서빙
├── 02_mcp_graphdb_server.py           # assert_read_only(), Read-Only Stdio MCP 서버 6종 도구
├── 03_online_feedback_to_golden.py    # append_feedback_candidate(): 오답 교정 -> Golden Set 환류
└── 04_visualize_demo.py               # main(): FastAPI · MCP · Closed-Loop 피드백 대시보드 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (Read-Only MCP GraphDB 서버 자가 검증)**:
  > "`02_mcp_graphdb_server.py --test`를 실행해 `assert_read_only()` 보안 검증과 6종 MCP 도구의 상태 점검 결과를 요약해줘."

- **프롬프트 예시 2 (온라인 피드백 -> Golden Set 환류 테스트)**:
  > "`03_online_feedback_to_golden.py`를 실행해 `datas/eval/feedback_candidates.jsonl`에 교정 데이터가 적재되는 흐름을 확인해줘."

- **프롬프트 예시 3 (프로덕션 서빙 대시보드 HTML 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch18_serving_dashboard.html`을 생성하고 Closed-Loop LLMOps 순환 구조를 정리해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test
python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/03_online_feedback_to_golden.py
python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/04_visualize_demo.py
# FastAPI 서버 기동 시: uvicorn chapters.ch18_fastapi_mcp_serving_and_feedback_loop.01_fastapi_agent_server:app --reload --port 8000
```

- **로컬 시각화 결과 파일:** [`ch18_serving_dashboard.html`](../../datas/viz/ch18_serving_dashboard.html) · [`docs/viz/ch18_serving_dashboard.html`](../../docs/viz/ch18_serving_dashboard.html)
- **Web PPT 라이브 미리보기:** [ch18_serving_dashboard.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch18_serving_dashboard.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] `02_mcp_graphdb_server.py --test`에서 쓰기 쿼리 차단(`assert_read_only`)이 통과하는가?
- [ ] `03_online_feedback_to_golden.py` 실행 시 `datas/eval/feedback_candidates.jsonl`에 피드백이 누적되는가?
- [ ] `datas/viz/ch18_serving_dashboard.html` 대시보드가 정상 생성되었는가?

> **💡 실무 팁 (Production Tip):** 운영 에이전트에게 DB를 직접 열 때는 반드시 Read-Only MCP 계층을 두고, 사용자가 수정해 준 오답은 즉시 Golden Set 후보(`feedback_candidates.jsonl`)로 환류시켜 시간이 갈수록 똑똑해지는 닫힌 루프를 만드세요.
