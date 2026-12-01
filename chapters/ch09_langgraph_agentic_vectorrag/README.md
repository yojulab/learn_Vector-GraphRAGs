# Ch.09 동일 예제 기반 VectorRAG v1 vs v2(Metadata + CRAG) (`chapters/ch09_langgraph_agentic_vectorrag`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_prepare_unified_data.py`로 `datas/raw/raw_data_v3.json`을 정제·청킹하고 한글 에피소드 제목·요약을 매핑한다.
- **학습 목표 2**: `VectorRAGBaselineV1`이 `'1화 탄지로'` 질의에서 에피소드 조건을 무시하고 11화(츠즈미 저택)로 오검색하는 문제를 재현한다.
- **학습 목표 3**: `CRAGState` 파이프라인(`extract_metadata_filter` -> `retrieve_with_filter` -> `grade_documents` -> `rewrite_query`)으로 v2가 1화(잔혹)를 정확 검색하고 한글로 답변함을 검증한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 3 · LangGraph Agentic VectorRAG (Ch.08~09)** | `chapters/ch09_langgraph_agentic_vectorrag/` | 동일한 26화 에피소드(58청크) 위에서 v1 Baseline 오검색을 v2 Metadata+CRAG로 교정 | `VectorRAG v1 vs v2` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    DATA["01_prepare_unified_data.py (26화 · 58청크)"] --> V1["02_vectorrag_v1_baseline.py (11화 오검색)"]
    DATA --> V2["03_vectorrag_v2_metadata_crag.py (extract_metadata_filter + CRAG)"]
    V2 --> GRADE{"grade_documents()"}
    GRADE -- "재작성" --> V2
    V1 --> CMP["04_visualize_demo.py -> ch09_v1_vs_v2.html (한글 비교)"]
    GRADE --> CMP
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch09_langgraph_agentic_vectorrag/
├── README.md                           # 단원 안내서
├── 01_prepare_unified_data.py          # load_unified_episodes(), chunk_episodes(): 통합 청킹 준비
├── 02_vectorrag_v1_baseline.py         # VectorRAGBaselineV1: 단순 Top-K 기준선 (v1)
├── 03_vectorrag_v2_metadata_crag.py    # CRAGState 기반 메타데이터 필터 + 자기수정 RAG (v2)
└── 04_visualize_demo.py                # main(): v1 vs v2 한글 Side-by-Side 비교 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
python chapters/ch09_langgraph_agentic_vectorrag/01_prepare_unified_data.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (동일 예제 청크 준비 및 상태 점검)**:
  > "`01_prepare_unified_data.py`를 실행해 26개 에피소드에서 생성된 청크 수와 한글 제목 매핑을 요약해줘."

- **프롬프트 예시 2 (VectorRAG v1 vs v2 실측 대조)**:
  > "`02_vectorrag_v1_baseline.py`와 `03_vectorrag_v2_metadata_crag.py`를 실행해 `'1화 탄지로'` 질의에 대한 두 버전의 검색 결과 차이를 비교해줘."

- **프롬프트 예시 3 (한글 Side-by-Side 비교 HTML 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch09_v1_vs_v2.html`을 생성하고 왜 v2가 정답(1화 잔혹)을 찾았는지 설명해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch09_langgraph_agentic_vectorrag/01_prepare_unified_data.py
python chapters/ch09_langgraph_agentic_vectorrag/02_vectorrag_v1_baseline.py
python chapters/ch09_langgraph_agentic_vectorrag/03_vectorrag_v2_metadata_crag.py
python chapters/ch09_langgraph_agentic_vectorrag/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch09_v1_vs_v2.html`](../../datas/viz/ch09_v1_vs_v2.html) · [`docs/viz/ch09_v1_vs_v2.html`](../../docs/viz/ch09_v1_vs_v2.html)
- **Web PPT 라이브 미리보기:** [ch09_v1_vs_v2.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch09_v1_vs_v2.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 동일 예제(`raw_data_v3.json`)에서 v1이 왜 11화를 반환했는지 원인을 설명할 수 있는가?
- [ ] v2 CRAG의 `extract_metadata_filter()`가 `'1화'` 조건을 추출해 오검색을 차단했는가?
- [ ] `datas/viz/ch09_v1_vs_v2.html`의 출력이 한글 제목·요약과 함께 선명히 표시되는가?

> **💡 실무 팁 (Production Tip):** v2 Metadata+CRAG는 단일 문서 필터링 정확도는 크게 높여주지만(v1 `0.430` → v2 `0.620`), 여전히 문서 간 인물 관계(멀티홉)는 해결하지 못하므로 Ch.10 온톨로지로 넘어갑니다.
