# Ch.03 청킹 전략과 벡터 인덱스 (KNN · HNSW · pgvector) (`chapters/ch03_chunking_and_vector_indexing`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `datas/raw/documents.csv`를 대상으로 4종 청킹 전략의 청크 수·평균 길이·문맥 단절 차이를 정량 비교한다.
- **학습 목표 2**: Exact KNN($O(N)$) 대비 HNSW 다층 그래프 인덱스($O(\log N)$)의 속도·재현율 트레이드오프를 실험한다.
- **학습 목표 3**: PostgreSQL `pgvector` 기반 벡터 테이블 생성·적재·근사 탐색을 실습한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 1 · RAG 본질과 벡터화 (Ch.01~03)** | `chapters/ch03_chunking_and_vector_indexing/` | 4종 청킹 전략(60/0 · 80/15 · 150/30 · 120/20) 경계 비교 및 KNN vs HNSW 근사 탐색 검증 | `Chunking · HNSW · pgvector` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    RAW["datas/raw/documents.csv (30건)"] --> CHK["01_chunking_strategies.py (4종 청킹)"]
    CHK --> HNSW["02_knn_ann_hnsw_lab.py (KNN vs HNSW)"]
    CHK --> PG["03_vector_index_pinecone_pgvector.py (pgvector)"]
    CHK --> VIZ["04_visualize_demo.py -> ch03_chunk_boundaries.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch03_chunking_and_vector_indexing/
├── README.md                             # 단원 안내서
├── 01_chunking_strategies.py             # run_chunking_comparison(): 4종 청킹 경계 · 청크 수 비교
├── 02_knn_ann_hnsw_lab.py                # Exact KNN vs ANN/HNSW 지연시간 · 리콜 비교
├── 03_vector_index_pinecone_pgvector.py  # PostgreSQL pgvector / Pinecone 인덱스 연동
└── 04_visualize_demo.py                  # main(): 4종 청크 경계 하이라이트 & 막대 차트 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/raw/documents.csv datas/eval/queries.csv

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (4종 청킹 전략 정량 비교 실행)**:
  > "`01_chunking_strategies.py`의 `run_chunking_comparison()`을 실행해 `60/0`, `80/15`, `150/30`, `120/20(문장경계)` 전략별 청크 수와 평균 길이를 표로 정리해줘."

- **프롬프트 예시 2 (KNN vs HNSW 탐색 벤치마크)**:
  > "`02_knn_ann_hnsw_lab.py`를 실행해 정확도와 탐색 지연시간의 차이를 분석해줘."

- **프롬프트 예시 3 (청크 경계 시각화 HTML 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch03_chunk_boundaries.html`을 생성하고 Overlap=0일 때 끊어지는 문맥 사례를 설명해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch03_chunking_and_vector_indexing/01_chunking_strategies.py
python chapters/ch03_chunking_and_vector_indexing/02_knn_ann_hnsw_lab.py
python chapters/ch03_chunking_and_vector_indexing/03_vector_index_pinecone_pgvector.py
python chapters/ch03_chunking_and_vector_indexing/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch03_chunk_boundaries.html`](../../datas/viz/ch03_chunk_boundaries.html) · [`docs/viz/ch03_chunk_boundaries.html`](../../docs/viz/ch03_chunk_boundaries.html)
- **Web PPT 라이브 미리보기:** [ch03_chunk_boundaries.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch03_chunk_boundaries.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 고정 미세(`60/0`)에서 문장 경계 보존(`120/20`)까지 4종 청킹 결과를 비교했는가?
- [ ] HNSW의 계층형 그래프 구조가 왜 $O(\log N)$ 탐색을 가능하게 하는지 설명할 수 있는가?
- [ ] `datas/viz/ch03_chunk_boundaries.html`에서 4종 전략 경계 하이라이트가 정상 렌더링되는가?

> **💡 실무 팁 (Production Tip):** Overlap을 과도하게 키우면(예: 50% 이상) 중복 토큰 비용과 인덱스 크기가 급증하므로, 한국어 문장 구분자(`. ! ?`) 우선 분할 + `15~20%` Overlap 조합이 실무 기준선입니다.
