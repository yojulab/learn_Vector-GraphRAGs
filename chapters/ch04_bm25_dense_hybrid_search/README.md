# Ch.04 BM25 + Dense 하이브리드 검색 & RRF 순위 융합 (`chapters/ch04_bm25_dense_hybrid_search`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: BM25 희소 검색과 Dense 임베딩 검색이 각각 실패하는 질의 유형(동의어 누락 vs 고유명사 누락)을 확인한다.
- **학습 목표 2**: 스케일이 다른 두 점수를 정규화 없이 결합하는 `RRF(d) = 1/(k + r_BM25) + 1/(k + r_Dense)` 수식을 구현한다.
- **학습 목표 3**: 질의 Q9(`판소리 춘향가`)에서 `D15 (한국 전통 음악 가야금)`가 BM25 #16에서 Dense #2의 도움으로 RRF #3으로 상승하는 순위 역전을 시각화한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 2 · 실무형 VectorRAG 고도화 (Ch.04~07)** | `chapters/ch04_bm25_dense_hybrid_search/` | 키워드(BM25)와 의미(Dense) 각각의 맹점을 Reciprocal Rank Fusion(RRF)으로 보완 | `Hybrid Search · RRF` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    Q["질의 Q9 (판소리 춘향가...)"] --> BM["01/02: BM25 키워드 순위"]
    Q --> DN["02: Dense 의미 순위"]
    BM --> RRF["03_rrf_hybrid_fusion.py: rrf_search_detailed(k=60)"]
    DN --> RRF
    RRF --> VIZ["04_visualize_demo.py -> ch04_rrf_bump_chart.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch04_bm25_dense_hybrid_search/
├── README.md                  # 단원 안내서
├── 01_indexing_bm25.py        # BM25 토크나이징 및 역인덱스 생성
├── 02_bm25_vs_dense.py        # BM25 단독 vs Dense 단독 검색 결과 대비
├── 03_rrf_hybrid_fusion.py    # rrf_search_detailed(): 문서 제목 포함 RRF 융합 구현
└── 04_visualize_demo.py       # main(): Q9 문서명 기반 BM25/Dense/RRF 순위 변동 Bump Chart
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

- **프롬프트 예시 1 (BM25 단독 vs Dense 단독 비교)**:
  > "`02_bm25_vs_dense.py`를 실행해 키워드 검색과 의미 검색이 엇갈리는 대표 문서와 순위 차이를 정리해줘."

- **프롬프트 예시 2 (RRF 하이브리드 순위 역전 검증)**:
  > "`03_rrf_hybrid_fusion.py`의 `rrf_search_detailed()`를 실행해 Q9 질의에서 `D15`와 `D30`의 순위 변화를 표로 출력해줘."

- **프롬프트 예시 3 (Bump Chart 시각화 업데이트)**:
  > "`04_visualize_demo.py`를 실행해 `ch04_rrf_bump_chart.html`을 생성하고 문서 제목(`D9`, `D15`, `D30`) 매핑이 정상인지 확인해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch04_bm25_dense_hybrid_search/01_indexing_bm25.py
python chapters/ch04_bm25_dense_hybrid_search/02_bm25_vs_dense.py
python chapters/ch04_bm25_dense_hybrid_search/03_rrf_hybrid_fusion.py
python chapters/ch04_bm25_dense_hybrid_search/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch04_rrf_bump_chart.html`](../../datas/viz/ch04_rrf_bump_chart.html) · [`docs/viz/ch04_rrf_bump_chart.html`](../../docs/viz/ch04_rrf_bump_chart.html)
- **Web PPT 라이브 미리보기:** [ch04_rrf_bump_chart.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch04_rrf_bump_chart.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 원시 점수를 직접 더하지 않고 순위(Rank) 역수를 합산하는 RRF의 이유를 설명할 수 있는가?
- [ ] 질의 Q9에서 `D15 (한국 전통 음악 가야금)`의 RRF 순위 역전 결과를 확인했는가?
- [ ] `datas/viz/ch04_rrf_bump_chart.html`에 `D?` 코드뿐 아니라 문서 제목이 함께 표시되는가?

> **💡 실무 팁 (Production Tip):** RRF의 스무딩 상수 `k=60`은 상위권 순위 차이는 보존하면서 극단적 아웃라이어 점수가 결과를 독식하지 않게 막아주는 실무 기본값입니다.
