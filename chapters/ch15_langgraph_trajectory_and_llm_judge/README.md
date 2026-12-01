# Ch.15 결정론적 가드레일 · Trajectory · Position-Swap LLM Judge (`chapters/ch15_langgraph_trajectory_and_llm_judge`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_deterministic_guardrails.py`(`validate_readonly_cypher`, `mask_pii`)로 `DELETE`/`CREATE`/`MERGE`와 개인정보 유출을 결정론적으로 차단한다.
- **학습 목표 2**: `02_layer3_trajectory_eval.py`(`evaluate_trajectory`)로 LangGraph 에이전트가 기대 라우팅 경로를 밟았는지 검증한다.
- **학습 목표 3**: `03_layer4_llm_as_a_judge.py`(`pairwise_with_position_swap`)로 정방향/역방향 교차 채점을 수행해 Position Bias를 제거한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 5 · 4계층 EDD 평가 & 통합 벤치마크 (Ch.14~16)** | `chapters/ch15_langgraph_trajectory_and_llm_judge/` | 쓰기 쿼리·PII 차단 가드레일과 에이전트 경로(Layer 3) · 위치 편향 제거 A/B Judge(Layer 4) 구축 | `EDD · Layer 3~4` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    GRD["01_deterministic_guardrails.py (Read-Only + PII)"] --> L3["02_layer3_trajectory_eval.py (경로 일치율)"]
    L3 --> L4["03_layer4_llm_as_a_judge.py: pairwise_with_position_swap()"]
    L4 --> VIZ["04_visualize_demo.py -> ch15_judge_heatmap.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch15_langgraph_trajectory_and_llm_judge/
├── README.md                        # 단원 안내서
├── 01_deterministic_guardrails.py   # validate_readonly_cypher(), mask_pii() 결정론적 보안 가드
├── 02_layer3_trajectory_eval.py     # evaluate_trajectory(): 에이전트 노드 전이 일치율 평가
├── 03_layer4_llm_as_a_judge.py      # pairwise_with_position_swap(): Position Bias 제거 Judge
└── 04_visualize_demo.py             # main(): 가드레일 차단 로그 & 2x2 Position-Swap 히트맵 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/eval/golden_qa.jsonl

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (결정론적 보안 가드레일 검증)**:
  > "`01_deterministic_guardrails.py`를 실행해 `DELETE`/`MERGE` Cypher 차단과 전화번호·이메일 PII 마스킹 결과를 보여줘."

- **프롬프트 예시 2 (Layer 3 Trajectory 일치율 점검)**:
  > "`02_layer3_trajectory_eval.py`를 실행해 에이전트의 기대 경로 vs 실제 경로 일치 점수를 요약해줘."

- **프롬프트 예시 3 (Position-Swap Judge & 히트맵 생성)**:
  > "`03_layer4_llm_as_a_judge.py`와 `04_visualize_demo.py`를 실행해 `ch15_judge_heatmap.html`의 정방향/역방향 일관성을 확인해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch15_langgraph_trajectory_and_llm_judge/01_deterministic_guardrails.py
python chapters/ch15_langgraph_trajectory_and_llm_judge/02_layer3_trajectory_eval.py
python chapters/ch15_langgraph_trajectory_and_llm_judge/03_layer4_llm_as_a_judge.py
python chapters/ch15_langgraph_trajectory_and_llm_judge/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch15_judge_heatmap.html`](../../datas/viz/ch15_judge_heatmap.html) · [`docs/viz/ch15_judge_heatmap.html`](../../docs/viz/ch15_judge_heatmap.html)
- **Web PPT 라이브 미리보기:** [ch15_judge_heatmap.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch15_judge_heatmap.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] `validate_readonly_cypher()`가 모든 쓰기 키워드(`CREATE`, `DELETE`, `SET`, `MERGE`, `DROP`)를 100% 차단하는가?
- [ ] `pairwise_with_position_swap()`이 (A, B)와 (B, A) 교차 평가를 통해 위치 편향을 판별하는가?
- [ ] `datas/viz/ch15_judge_heatmap.html`의 2x2 히트맵이 정상 출력되는가?

> **💡 실무 팁 (Production Tip):** 보안/DB 쓰기 차단은 절대 LLM 프롬프트("삭제하지 마세요")에 맡기지 말고 반드시 Regex/AST 기반 결정론적 가드레일(`01_deterministic_guardrails.py`)로 강제하세요.
