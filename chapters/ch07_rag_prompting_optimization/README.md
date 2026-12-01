# Ch.07 RAG 프롬프팅 최적화 & 근거 인용 검증 (`chapters/ch07_rag_prompting_optimization`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: Chain-of-Thought(CoT)와 Few-Shot 템플릿으로 검색 근거 기반의 단계적 추론을 유도한다.
- **학습 목표 2**: Self-Consistency 다수결 투표와 Tree-of-Thoughts 패턴으로 비결정적 출력 변동을 줄인다.
- **학습 목표 3**: `verify_citations()` 정규식 검증기로 LLM 답변 속 `[chunk_id]`가 실제 검색 청크 풀에 존재하는지 자동 감사한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 2 · 실무형 VectorRAG 고도화 (Ch.04~07)** | `chapters/ch07_rag_prompting_optimization/` | CoT · Self-Consistency 추론과 `[chunk_id]` 정규식 기반 출처 무결성 검증으로 환각을 억제 | `CoT · Self-Consistency · Citation` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    COT["01_cot_and_fewshot.py"] --> SC["02_self_consistency_tot.py (다수결)"]
    SC --> CG["03_citation_grounding.py: build_grounded_prompt()"]
    CG --> VER["verify_citations() (정규식 [chunk_id] 감사)"]
    VER --> VIZ["04_visualize_demo.py -> ch07_citation_grounding.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch07_rag_prompting_optimization/
├── README.md                      # 단원 안내서
├── 01_cot_and_fewshot.py          # Chain-of-Thought & Few-Shot RAG 프롬프트 템플릿
├── 02_self_consistency_tot.py     # Self-Consistency 다수결 & ToT 추론 패턴
├── 03_citation_grounding.py       # SourceChunk, build_grounded_prompt(), verify_citations()
└── 04_visualize_demo.py           # main(): 클릭형 인용 배지 · 환각 탐지 인터랙티브 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
ls -lh datas/raw/raw_data_v3.json

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (근거 인용 무결성 검증 실행)**:
  > "`03_citation_grounding.py`의 `build_grounded_prompt()`와 `verify_citations()`를 실행해 유효 인용과 가짜 인용(`[ep99_fake]`) 탐지 결과를 보여줘."

- **프롬프트 예시 2 (CoT & Self-Consistency 비교)**:
  > "`01_cot_and_fewshot.py`와 `02_self_consistency_tot.py`의 프롬프트 전략 차이를 비교 요약해줘."

- **프롬프트 예시 3 (인용 하이라이트 리포트 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch07_citation_grounding.html`을 생성하고 클릭형 배지 동작을 확인해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch07_rag_prompting_optimization/01_cot_and_fewshot.py
python chapters/ch07_rag_prompting_optimization/02_self_consistency_tot.py
python chapters/ch07_rag_prompting_optimization/03_citation_grounding.py
python chapters/ch07_rag_prompting_optimization/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch07_citation_grounding.html`](../../datas/viz/ch07_citation_grounding.html) · [`docs/viz/ch07_citation_grounding.html`](../../docs/viz/ch07_citation_grounding.html)
- **Web PPT 라이브 미리보기:** [ch07_citation_grounding.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch07_citation_grounding.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] `verify_citations()`가 컨텍스트에 없는 `[chunk_id]` 인용을 탐지할 수 있는가?
- [ ] CoT와 Few-Shot 지침이 근거 없는 사전지식 사용을 어떻게 억제하는지 이해했는가?
- [ ] `datas/viz/ch07_citation_grounding.html`에서 인용 배지 클릭 시 원문 강조/환각 경고가 표시되는가?

> **💡 실무 팁 (Production Tip):** 프로덕션 RAG에서는 `verify_citations()`에서 미존재 ID가 1건이라도 검출되면 응답을 바로 반환하지 않고 재생성 또는 안전 거절(Abstain) 분기로 보냅니다.
