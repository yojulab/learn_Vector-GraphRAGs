# Ch.08 LangGraph 핵심 패턴 (State · 순환 루프 · Memory) (`chapters/ch08_langgraph_core_patterns`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `TypedDict` 기반 `SimpleState`/`AgentLoopState`와 Node/Edge 토폴로지를 설계한다.
- **학습 목표 2**: `route_after_retrieval` 조건부 엣지로 근거 부족 시 `rewrite_query -> retrieve` 순환 루프를 구현하고 `max_attempts` 가드를 건다.
- **학습 목표 3**: `MemorySaver` Checkpointer(`build_memory_graph()`)로 `thread_id`별 멀티턴 상태를 유지·복원한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 3 · LangGraph Agentic VectorRAG (Ch.08~09)** | `chapters/ch08_langgraph_core_patterns/` | 정적 단방향 LCEL 체인을 조건부 분기·순환 복구 루프·멀티턴 스레드 메모리를 갖춘 StateGraph로 전환 | `StateGraph · Checkpointer` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart TD
    S(["__start__"]) --> CLS["classify_route()"]
    CLS --> RET["retrieve_node()"]
    RET --> CHK{"route_after_retrieval()"}
    CHK -- "insufficient & attempts < max" --> RW["rewrite_query_node()"]
    RW --> RET
    CHK -- "sufficient" --> GEN["generate_node()"]
    GEN --> E(["__end__"])
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch08_langgraph_core_patterns/
├── README.md                          # 단원 안내서
├── 01_state_node_edge.py              # SimpleState, step_a(): StateGraph 최소 구조
├── 02_conditional_routing_loop.py     # AgentLoopState, build_routing_graph(): 조건부 순환 루프
├── 03_checkpointer_memory.py          # ChatState, build_memory_graph(): MemorySaver 멀티턴 상태
└── 04_visualize_demo.py               # main(): draw_mermaid() 토폴로지 & 상태 KPI HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/raw/raw_data_v3.json

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (LangGraph 조건부 순환 루프 실행)**:
  > "`02_conditional_routing_loop.py`를 실행해 `attempts` 증가와 `rewrite_query_node()` 재시도 흐름을 트레이싱해줘."

- **프롬프트 예시 2 (MemorySaver 멀티턴 스레드 확인)**:
  > "`03_checkpointer_memory.py`를 실행해 동일 `thread_id`에서 Turn 1 → Turn 2 상태가 누적되는 원리를 보여줘."

- **프롬프트 예시 3 (Mermaid 그래프 추출 및 시각화)**:
  > "`04_visualize_demo.py`를 실행해 `ch08_langgraph_flow.html`을 생성하고 노드·엣지 구성을 요약해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch08_langgraph_core_patterns/01_state_node_edge.py
python chapters/ch08_langgraph_core_patterns/02_conditional_routing_loop.py
python chapters/ch08_langgraph_core_patterns/03_checkpointer_memory.py
python chapters/ch08_langgraph_core_patterns/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch08_langgraph_flow.html`](../../datas/viz/ch08_langgraph_flow.html) · [`docs/viz/ch08_langgraph_flow.html`](../../docs/viz/ch08_langgraph_flow.html)
- **Web PPT 라이브 미리보기:** [ch08_langgraph_flow.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch08_langgraph_flow.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 순환 루프에서 무한 재시도를 방지하기 위한 `max_attempts` 가드 조건을 확인했는가?
- [ ] `MemorySaver` Checkpointer가 `thread_id` 단위로 상태를 격리·복원함을 이해했는가?
- [ ] `datas/viz/ch08_langgraph_flow.html`에 상태 머신 Mermaid 다이어그램과 실행 KPI가 표시되는가?

> **💡 실무 팁 (Production Tip):** 운영 환경에서는 인메모리 `MemorySaver` 대신 `PostgresSaver`로 교체하면 서버 재시작 후에도 대화 스레드와 중단 지점(Time-Travel)을 그대로 복구할 수 있습니다.
