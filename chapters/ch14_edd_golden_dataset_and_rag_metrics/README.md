# Ch.14 5종 Golden Dataset 구축 & Layer 1~2 정량 평가 (`chapters/ch14_edd_golden_dataset_and_rag_metrics`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_build_golden_dataset.py`(`load_golden_dataset`, `summarize_golden_dataset`)로 5종 질의(사실·필터·멀티홉·집계·답변불가) 균형 세트를 검증한다.
- **학습 목표 2**: `02_layer1_kg_index_audit.py`(`check_neo4j_indexes`, `check_apache_age_schema`)로 고아 노드 0건과 인덱스 무결성을 감사한다.
- **학습 목표 3**: `03_layer2_rag_and_cypher_eval.py`로 Precision@K, Recall@K, Faithfulness, Cypher 구문 정확도를 산출한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 5 · 4계층 EDD 평가 & 통합 벤치마크 (Ch.14~16)** | `chapters/ch14_edd_golden_dataset_and_rag_metrics/` | 체감 평가를 버리고 5종 Golden Set 기반 KG 무결성(Layer 1)과 RAG/Cypher 지표(Layer 2) 측정 | `EDD · Layer 1~2` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    GS["01_build_golden_dataset.py (5종 Golden Set)"] --> L1["02_layer1_kg_index_audit.py (KG/인덱스 감사)"]
    GS --> L2["03_layer2_rag_and_cypher_eval.py (P@K · R@K · Faithfulness · Cypher)"]
    L1 --> VIZ["04_visualize_demo.py -> ch14_edd_gauges.html"]
    L2 --> VIZ
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch14_edd_golden_dataset_and_rag_metrics/
├── README.md                           # 단원 안내서
├── 01_build_golden_dataset.py          # load_golden_dataset(), summarize_golden_dataset()
├── 02_layer1_kg_index_audit.py         # check_neo4j_indexes(), check_apache_age_schema()
├── 03_layer2_rag_and_cypher_eval.py    # compute_precision_recall(), compute_faithfulness(), check_cypher_syntax()
└── 04_visualize_demo.py                # main(): 5종 Golden Set 도넛 & Layer 1/2 지표 게이지 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/eval/queries_5types.jsonl datas/eval/golden_qa.jsonl

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (5종 Golden Dataset 분포 점검)**:
  > "`01_build_golden_dataset.py`를 실행해 `queries_5types.jsonl`과 `golden_qa.jsonl`의 5유형 분포를 표로 정리해줘."

- **프롬프트 예시 2 (Layer 1 KG 무결성 감사 실행)**:
  > "`02_layer1_kg_index_audit.py`를 실행해 Neo4j 인덱스와 Apache AGE 스키마에 고아 노드나 누락 인덱스가 없는지 보고해줘."

- **프롬프트 예시 3 (Layer 2 정량 지표 & 게이지 HTML 생성)**:
  > "`03_layer2_rag_and_cypher_eval.py`와 `04_visualize_demo.py`를 실행해 Precision/Recall/Faithfulness 점수와 `ch14_edd_gauges.html`을 확인해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch14_edd_golden_dataset_and_rag_metrics/01_build_golden_dataset.py
python chapters/ch14_edd_golden_dataset_and_rag_metrics/02_layer1_kg_index_audit.py
python chapters/ch14_edd_golden_dataset_and_rag_metrics/03_layer2_rag_and_cypher_eval.py
python chapters/ch14_edd_golden_dataset_and_rag_metrics/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch14_edd_gauges.html`](../../datas/viz/ch14_edd_gauges.html) · [`docs/viz/ch14_edd_gauges.html`](../../docs/viz/ch14_edd_gauges.html)
- **Web PPT 라이브 미리보기:** [ch14_edd_gauges.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch14_edd_gauges.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 5종 질의(`factual`, `filtered`, `multihop`, `aggregation`, `unanswerable`)가 Golden Set에 모두 포함되었는가?
- [ ] Layer 1 감사에서 Neo4j/AGE 고아 노드가 0건임이 확인되었는가?
- [ ] `datas/viz/ch14_edd_gauges.html`에 Layer 1/2 게이지가 정상 출력되는가?

> **💡 실무 팁 (Production Tip):** `unanswerable`(답변 불가) 유형을 Golden Set에 반드시 15~20% 포함해야 모델이 모르는 질문에도 억지로 지어내는 환각 퇴행을 조기에 잡아낼 수 있습니다.
