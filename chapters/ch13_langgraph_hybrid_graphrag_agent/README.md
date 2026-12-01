# Ch.13 LangGraph Hybrid GraphRAG 에이전트 & Self-Healing Cypher (`chapters/ch13_langgraph_hybrid_graphrag_agent`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_router_and_self_healing_cypher.py`의 `route_query()`로 질의를 4가지 경로로 동적 분기한다.
- **학습 목표 2**: `self_heal_cypher()`로 LLM이 생성한 잘못된 Cypher(소문자 관계명 `:fights`, `LIMIT` 누락 등)를 스키마 규칙으로 자동 교정한다.
- **학습 목표 3**: `02_hybrid_agent_neo4j_v3.py`와 `03_hybrid_agent_age_v4.py`로 Dual-Track 완성 에이전트를 실행한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 4 · LPG 온톨로지 & Dual-Track GraphRAG (Ch.10~13)** | `chapters/ch13_langgraph_hybrid_graphrag_agent/` | 질문 의도별 동적 라우팅(`vector`/`graph`/`hybrid`/`abstain`) 및 Cypher 오류 자가 교정 에이전트 통합 | `Hybrid Router · Self-Healing` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart TD
    Q["사용자 질의"] --> RT["route_query()"]
    RT --> V["vector (단일 사실)"]
    RT --> G["graph (멀티홉 · 집계)"]
    RT --> H["hybrid (문맥 + 관계)"]
    RT --> AB["abstain (도메인 외 거절)"]
    G --> CYP["Cypher 실행"]
    CYP -- "Syntax/Schema Error" --> HEAL["self_heal_cypher() (대문자 · LIMIT 복구)"]
    HEAL --> CYP
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch13_langgraph_hybrid_graphrag_agent/
├── README.md                              # 단원 안내서
├── 01_router_and_self_healing_cypher.py   # route_query(), self_heal_cypher() 핵심 엔진
├── 02_hybrid_agent_neo4j_v3.py            # Track A Neo4j v3 완성 하이브리드 에이전트
├── 03_hybrid_agent_age_v4.py              # Track B Apache AGE v4 완성 하이브리드 에이전트
└── 04_visualize_demo.py                   # main(): 클릭형 의도 라우터 시뮬레이터 & Diff HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
# Ch.11(Neo4j) 및 Ch.12(AGE) 적재 완료 상태에서 실행
python chapters/ch13_langgraph_hybrid_graphrag_agent/01_router_and_self_healing_cypher.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (동적 라우터 & Self-Healing Diff 테스트)**:
  > "`01_router_and_self_healing_cypher.py`를 실행해 4가지 질문 유형별 라우팅 결과와 깨진 Cypher 자동 수정 Diff를 보여줘."

- **프롬프트 예시 2 (Dual-Track 에이전트(v3 · v4) 비교 실행)**:
  > "`02_hybrid_agent_neo4j_v3.py`와 `03_hybrid_agent_age_v4.py`에 동일 멀티홉 질의를 실행해 응답 정확도를 비교해줘."

- **프롬프트 예시 3 (라우터 시뮬레이터 HTML 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch13_hybrid_router.html`을 생성하고 클릭형 시뮬레이터 동작을 확인해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch13_langgraph_hybrid_graphrag_agent/01_router_and_self_healing_cypher.py
python chapters/ch13_langgraph_hybrid_graphrag_agent/02_hybrid_agent_neo4j_v3.py
python chapters/ch13_langgraph_hybrid_graphrag_agent/03_hybrid_agent_age_v4.py
python chapters/ch13_langgraph_hybrid_graphrag_agent/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch13_hybrid_router.html`](../../datas/viz/ch13_hybrid_router.html) · [`docs/viz/ch13_hybrid_router.html`](../../docs/viz/ch13_hybrid_router.html)
- **Web PPT 라이브 미리보기:** [ch13_hybrid_router.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch13_hybrid_router.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] `abstain` 경로가 도메인 외 질문(예: 서울 방문 일정)을 환각 없이 안전하게 거절하는가?
- [ ] `self_heal_cypher()`가 소문자 관계명과 누락된 `LIMIT`을 자동 교정하는가?
- [ ] `datas/viz/ch13_hybrid_router.html`에서 4종 질의 버튼 클릭 시 판단 근거가 전환되는가?

> **💡 실무 팁 (Production Tip):** 모든 질문을 GraphDB로 보내면 단순 사실 검색까지 지연이 생기므로, `route_query()`로 Vector/Graph/Hybrid/Abstain을 나누어 비용과 응답 속도를 함께 최적화해야 합니다.
