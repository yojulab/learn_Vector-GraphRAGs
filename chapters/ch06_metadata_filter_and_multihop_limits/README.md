# Ch.06 메타데이터 필터링 & 멀티홉(2-Hop) 한계 도출 (`chapters/ch06_metadata_filter_and_multihop_limits`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `datas/raw/documents_meta.csv`를 인덱싱하고 `self_query_filter()`로 자연어에서 `author` · `category` 구조화 필터를 추출한다.
- **학습 목표 2**: `datas/eval/queries_multihop.csv`를 이용해 1-Hop 문서는 찾지만 연결된 2-Hop 정답 문서를 놓치는 단절 현상을 실측한다.
- **학습 목표 3**: VectorRAG의 구조적 한계가 Part 4 GraphRAG 도입의 필연적 배경임을 도출한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 2 · 실무형 VectorRAG 고도화 (Ch.04~07)** | `chapters/ch06_metadata_filter_and_multihop_limits/` | Self-Query 필터링의 성공과 단일 VectorRAG가 2-Hop 관계 추론에서 단절되는 원인을 실증 | `Self-Query · 2-Hop Gap` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    META["01_indexing_with_metadata.py"] --> SQ["02_self_query_retriever.py: self_query_filter()"]
    SQ --> H1["1-Hop 문서 회수 (성공)"]
    H1 -. "03_multihop_failure_analysis.py (관계 Edge 부재로 단절)" .-> H2["2-Hop 정답 문서 (누락)"]
    H2 --> VIZ["04_visualize_demo.py -> ch06_multihop_gap.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch06_metadata_filter_and_multihop_limits/
├── README.md                          # 단원 안내서
├── 01_indexing_with_metadata.py       # author/category 메타데이터 포함 인덱싱
├── 02_self_query_retriever.py         # self_query_filter(): queries_meta.csv 기반 필터 추출
├── 03_multihop_failure_analysis.py    # queries_multihop.csv 기반 2-Hop 실패율 실측 분석
└── 04_visualize_demo.py               # main(): 1-Hop vs 2-Hop 단절 카드 · 실측 표 · Mermaid HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/raw/documents_meta.csv datas/eval/queries_meta.csv datas/eval/queries_multihop.csv

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (Self-Query 구조화 필터 테스트)**:
  > "`02_self_query_retriever.py`의 `self_query_filter()`를 실행해 자연어 질의에서 `author`와 `category` 필터가 어떻게 추출되는지 확인해줘."

- **프롬프트 예시 2 (2-Hop 멀티홉 실패 분석 실행)**:
  > "`03_multihop_failure_analysis.py`를 실행해 1-Hop 회수 성공 사례와 2-Hop 정답 누락 사례를 비교해줘."

- **프롬프트 예시 3 (멀티홉 단절 다이어그램 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch06_multihop_gap.html`을 생성하고 GraphRAG가 해결해야 할 핵심 갭을 설명해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch06_metadata_filter_and_multihop_limits/01_indexing_with_metadata.py
python chapters/ch06_metadata_filter_and_multihop_limits/02_self_query_retriever.py
python chapters/ch06_metadata_filter_and_multihop_limits/03_multihop_failure_analysis.py
python chapters/ch06_metadata_filter_and_multihop_limits/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch06_multihop_gap.html`](../../datas/viz/ch06_multihop_gap.html) · [`docs/viz/ch06_multihop_gap.html`](../../docs/viz/ch06_multihop_gap.html)
- **Web PPT 라이브 미리보기:** [ch06_multihop_gap.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch06_multihop_gap.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] Self-Query 필터링이 단일 엔티티 조건 검색 정확도를 어떻게 높이는지 확인했는가?
- [ ] `김민수가 쓴 문서와 같은 카테고리의 다른 문서` 같은 2-Hop 질의가 왜 끊기는지 설명할 수 있는가?
- [ ] `datas/viz/ch06_multihop_gap.html`의 1-Hop vs 2-Hop 테이블이 정상 출력되는가?

> **💡 실무 팁 (Production Tip):** 메타데이터 필터 조건이 너무 엄격해 결과가 0건이 될 때는 LangGraph 조건부 분기로 필터를 완화(Relaxation)하거나 GraphDB 탐색으로 폴백하도록 설계합니다.
