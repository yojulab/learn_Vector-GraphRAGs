# Ch.16 동일 예제 v1 ~ v4 통합 벤치마크 & 트레이드오프 (`chapters/ch16_unified_benchmark_vector_vs_graph`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_run_v1_to_v4_benchmark.py`로 5종 질의에 대해 v1(`0.430`), v2(`0.620`), v3(`0.910`), v4(`0.894`) 성능을 정량 측정한다.
- **학습 목표 2**: 특히 `multihop`과 `aggregation`에서 v1(`0.25`/`0.10`) 대비 v3 Neo4j(`0.92`/`0.95`) · v4 AGE(`0.88`/`0.93`)의 압도적 격차를 확인한다.
- **학습 목표 3**: `03_cost_latency_tradeoff.py`(`recommend_architecture`)로 인프라·지연시간·정확도 조건에 맞는 최적 트랙을 선정한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 5 · 4계층 EDD 평가 & 통합 벤치마크 (Ch.14~16)** | `chapters/ch16_unified_benchmark_vector_vs_graph/` | 동일 데이터셋 위에서 v1(Baseline) · v2(CRAG) · v3(Neo4j) · v4(Apache AGE)를 정면 비교해 스코어카드 산출 | `Unified Benchmark v1~v4` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    DATA["5종 Golden Set"] --> RUN["01_run_v1_to_v4_benchmark.py"]
    RUN --> RPT["02_generate_scorecard_report.py (v1:0.43 / v2:0.62 / v3:0.91 / v4:0.89)"]
    RUN --> TR["03_cost_latency_tradeoff.py: recommend_architecture()"]
    RPT --> VIZ["04_visualize_demo.py -> ch16_v1_to_v4_scorecard.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch16_unified_benchmark_vector_vs_graph/
├── README.md                          # 단원 안내서
├── 01_run_v1_to_v4_benchmark.py       # load_queries(), run_benchmark(): v1~v4 5유형 정면 벤치마크
├── 02_generate_scorecard_report.py    # 통합 스코어카드 마크다운/표 리포트 생성
├── 03_cost_latency_tradeoff.py        # recommend_architecture(): 비용 · 지연 · 정확도 의사결정
└── 04_visualize_demo.py               # main(): 레이더 차트 + 지연시간 버블 차트 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/eval/queries_5types.jsonl datas/processed/knowledge_graph_v1.json

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (v1~v4 5종 질의 벤치마크 실행)**:
  > "`01_run_v1_to_v4_benchmark.py`를 실행해 v1, v2, v3, v4의 평균 점수 및 `multihop`/`aggregation` 세부 점수를 비교해줘."

- **프롬프트 예시 2 (비용·지연시간 아키텍처 추천 실행)**:
  > "`03_cost_latency_tradeoff.py`의 `recommend_architecture()` 결과를 바탕으로 상황별(단순 문서 QA vs RDB 통합 vs 고난도 그래프) 추천안을 정리해줘."

- **프롬프트 예시 3 (레이더 & 버블 차트 스코어카드 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch16_v1_to_v4_scorecard.html`을 생성해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch16_unified_benchmark_vector_vs_graph/01_run_v1_to_v4_benchmark.py
python chapters/ch16_unified_benchmark_vector_vs_graph/02_generate_scorecard_report.py
python chapters/ch16_unified_benchmark_vector_vs_graph/03_cost_latency_tradeoff.py
python chapters/ch16_unified_benchmark_vector_vs_graph/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch16_v1_to_v4_scorecard.html`](../../datas/viz/ch16_v1_to_v4_scorecard.html) · [`docs/viz/ch16_v1_to_v4_scorecard.html`](../../docs/viz/ch16_v1_to_v4_scorecard.html)
- **Web PPT 라이브 미리보기:** [ch16_v1_to_v4_scorecard.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch16_v1_to_v4_scorecard.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 동일 데이터셋 기준 v1(0.430) -> v2(0.620) -> v3(0.910)/v4(0.894) 격차가 재현되는가?
- [ ] 멀티홉과 집계 질의에서 VectorRAG가 왜 구조적으로 한계를 가지는지 수치로 설명할 수 있는가?
- [ ] `datas/viz/ch16_v1_to_v4_scorecard.html`의 레이더 차트와 버블 차트가 정상 렌더링되는가?

> **💡 실무 팁 (Production Tip):** 무조건 최고 점수인 v3(Neo4j)만 고집하지 말고, 기존 PostgreSQL 인프라를 그대로 활용할 수 있는 경우 v4(Apache AGE, `0.894`)가 TCO 관점에서 더 현명한 선택일 수 있습니다.
