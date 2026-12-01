# Ch.05 쿼리 변환(HyDE) · Reranking · 문맥 압축 (`chapters/ch05_query_transform_rerank_compress`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: HyDE(가상 정답 문서 생성 후 임베딩)를 통해 짧은 질의와 정답 문서 간 의미 공간 거리를 좁힌다.
- **학습 목표 2**: 1차 Bi-Encoder 후보 추출 뒤 Cross-Encoder Reranking으로 Top-K 정밀도를 끌어올린다.
- **학습 목표 3**: `D1 ~ D8` 문서(`datas/raw/documents.csv`)의 압축 전(Raw) vs 후(Compressed) 글자 수 절감률과 원문을 비교한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 2 · 실무형 VectorRAG 고도화 (Ch.04~07)** | `chapters/ch05_query_transform_rerank_compress/` | 짧은 질의-긴 문서 간 임베딩 갭을 HyDE로 메우고 Rerank · 문맥 압축으로 노이즈를 제거 | `HyDE · Rerank · Compression` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    Q["짧은 사용자 질의"] --> HYDE["01_hyde_query_expansion.py (가상 답변 임베딩)"]
    HYDE --> RR["02_reranking_experiment.py (Cross-Encoder 재정렬)"]
    RR --> COMP["03_contextual_compression.py (노이즈 문장 제거)"]
    COMP --> VIZ["04_visualize_demo.py -> ch05_compression_chart.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch05_query_transform_rerank_compress/
├── README.md                        # 단원 안내서
├── 01_hyde_query_expansion.py       # HyDE 가상 문서 기반 질의 확장 실험
├── 02_reranking_experiment.py       # 1차 검색 후보 Cross-Encoder 재순위화
├── 03_contextual_compression.py     # compressed_documents.csv 기반 문맥 압축 및 절감률 측정
└── 04_visualize_demo.py             # main(): D1~D8 문서명 명시 막대 차트 & 원문/압축 비교 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/raw/documents.csv datas/processed/compressed_documents.csv

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (HyDE 쿼리 확장 비교 실행)**:
  > "`01_hyde_query_expansion.py`를 실행해 원 질문과 가상 문서(HyDE) 임베딩 간 검색 후보 변화를 비교해줘."

- **프롬프트 예시 2 (문맥 압축 전후 토큰/글자 수 분석)**:
  > "`03_contextual_compression.py`를 실행하고 `D1~D8` 각 문서의 압축 전후 길이와 절감률(%)을 표로 요약해줘."

- **프롬프트 예시 3 (D1~D8 상세 비교 차트 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch05_compression_chart.html`을 생성하고 가장 높은 압축률을 보인 문서를 알려줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch05_query_transform_rerank_compress/01_hyde_query_expansion.py
python chapters/ch05_query_transform_rerank_compress/02_reranking_experiment.py
python chapters/ch05_query_transform_rerank_compress/03_contextual_compression.py
python chapters/ch05_query_transform_rerank_compress/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch05_compression_chart.html`](../../datas/viz/ch05_compression_chart.html) · [`docs/viz/ch05_compression_chart.html`](../../docs/viz/ch05_compression_chart.html)
- **Web PPT 라이브 미리보기:** [ch05_compression_chart.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch05_compression_chart.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] HyDE가 모든 질의(예: 최신 고유 코드)에 유리하지는 않은 이유와 적용 기준을 설명할 수 있는가?
- [ ] `D1 ~ D8`이 `datas/raw/documents.csv`의 어떤 문서들인지 제목과 함께 확인했는가?
- [ ] `datas/viz/ch05_compression_chart.html`에서 원문과 압축본 대조가 정상 동작하는가?

> **💡 실무 팁 (Production Tip):** Reranker를 Top-100 전체에 돌리면 지연시간이 급증하므로, 1차 RRF로 Top-20만 회수한 뒤 Rerank하고 Top-5에 Contextual Compression을 거는 3단 파이프라인이 비용·속도 최적점입니다.
