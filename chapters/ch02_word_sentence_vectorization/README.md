# Ch.02 단어 · 문장 벡터화 원리와 의미 공간 (`chapters/ch02_word_sentence_vectorization`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: 희소 표현(One-Hot)에서 단어·문장 밀집 임베딩(Mean Pooling)으로 진화한 원리를 이해한다.
- **학습 목표 2**: `cosine_sim`, Dot Product, `l2_dist` 세 가지 거리 측정 지표를 직접 계산해 비교한다.
- **학습 목표 3**: PCA 3D 투영으로 인간 군집과 혈귀 군집이 의미 공간상에서 분리되는 모습을 인터랙티브 차트로 확인한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 1 · RAG 본질과 벡터화 (Ch.01~03)** | `chapters/ch02_word_sentence_vectorization/` | One-Hot 직교 한계를 넘어 밀집 임베딩과 코사인/내적/L2 거리, 3D 군집 분리를 시각화 | `Vector 기초 · PCA 3D` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    W2S["01_word_to_sentence_embedding.py"] --> POOL["One-Hot -> Dense Mean Pooling"]
    SIM["02_similarity_metrics_calc.py"] --> MET["cosine_sim() / Dot / l2_dist()"]
    PCA["03_embedding_2d_3d_visual.py"] --> PROJ["PCA 2D/3D 의미 공간 투영"]
    PROJ --> VIZ["04_visualize_demo.py -> ch02_3d_vector_space.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch02_word_sentence_vectorization/
├── README.md                          # 단원 안내서
├── 01_word_to_sentence_embedding.py   # One-Hot 직교 한계 vs Sentence Embedding 실험
├── 02_similarity_metrics_calc.py      # cosine_sim(), l2_dist(), 내적 유사도 직접 계산
├── 03_embedding_2d_3d_visual.py       # PCA 기반 2D/3D 의미 공간 좌표 계산
└── 04_visualize_demo.py               # main(): 인간 vs 혈귀 3D 의미 공간 Plotly HTML 생성
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
# 인메모리 예제 벡터 사용 (별도 DB 적재 불필요)

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (One-Hot vs 문장 임베딩 비교 실행)**:
  > "`chapters/ch02_word_sentence_vectorization/01_word_to_sentence_embedding.py`를 실행해 동의어/연관 문장 간 유사도 차이를 분석해줘."

- **프롬프트 예시 2 (Cosine · Dot · L2 거리 수치 검증)**:
  > "`02_similarity_metrics_calc.py`의 `cosine_sim()`과 `l2_dist()` 결과를 실행하고, 정규화 여부에 따라 순위가 어떻게 달라지는지 설명해줘."

- **프롬프트 예시 3 (3D 의미 벡터 공간 HTML 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch02_3d_vector_space.html`을 갱신하고 인간·혈귀 두 군집의 분리 특징을 요약해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch02_word_sentence_vectorization/01_word_to_sentence_embedding.py
python chapters/ch02_word_sentence_vectorization/02_similarity_metrics_calc.py
python chapters/ch02_word_sentence_vectorization/03_embedding_2d_3d_visual.py
python chapters/ch02_word_sentence_vectorization/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch02_3d_vector_space.html`](../../datas/viz/ch02_3d_vector_space.html) · [`docs/viz/ch02_3d_vector_space.html`](../../docs/viz/ch02_3d_vector_space.html)
- **Web PPT 라이브 미리보기:** [ch02_3d_vector_space.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch02_3d_vector_space.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] One-Hot 벡터의 내적이 0이 되는 직교성 한계를 설명할 수 있는가?
- [ ] Cosine 유사도, Dot Product, L2 거리의 수식과 적용 조건 차이를 구분했는가?
- [ ] `datas/viz/ch02_3d_vector_space.html`에서 인간 vs 혈귀 3D 군집이 확인되는가?

> **💡 실무 팁 (Production Tip):** 임베딩 모델이 L2 정규화된 벡터를 반환하면 Cosine 유사도와 내적(Dot Product)이 동일해져 `pgvector` HNSW 연산 속도를 크게 높일 수 있습니다.
