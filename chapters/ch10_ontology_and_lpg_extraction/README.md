# Ch.10 도메인 온톨로지 설계 & LPG 추출/정규화 (`chapters/ch10_ontology_and_lpg_extraction`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_lpg_schema.py`(`LPGNode`, `LPGEdge`, `LPGGraph`)로 `인간`/`혈귀` 노드 라벨과 24종 표준 관계 동사를 정의한다.
- **학습 목표 2**: `02_extract_lpg_baseline.py`(기초 자유 추출)의 중복 문제와 `03_extract_lpg_production.py`(별칭 통합·무결성 정규화)의 차이를 비교한다.
- **학습 목표 3**: `04_visualize_demo.py`로 **Master-Slave 인터랙티브 LPG 지식그래프**(DEMO Not DB · 한글 Rule-Based 검색창 · 예제 버튼 3종 · 실시간 Cypher 생성)를 구현한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 4 · LPG 온톨로지 & Dual-Track GraphRAG (Ch.10~13)** | `chapters/ch10_ontology_and_lpg_extraction/` | 자유 추출의 개체 파편화를 막는 Pydantic LPG 스키마 정의 및 19노드·310관계 정규화 + Master-Slave 탐색기 구축 | `Ontology · LPG · Master-Slave KG` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    SCR["scrape_episodes.py -> datas/raw/raw_data.json"] --> SCH["01_lpg_schema.py (Pydantic v2)"]
    SCH --> BASE["02_extract_lpg_baseline.py (중복 발생)"]
    SCH --> PROD["03_extract_lpg_production.py -> lpg_knowledge_graph.json"]
    PROD --> VIZ["04_visualize_demo.py -> ch10_lpg_graph.html (Master-Slave)"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch10_ontology_and_lpg_extraction/
├── README.md                      # 단원 안내서
├── lpg_schema.py                  # 공용 Pydantic v2 LPGNode, LPGEdge, LPGGraph 스키마
├── scrape_episodes.py             # Playwright 위키피디아 에피소드 수집·정제기
├── 01_lpg_schema.py               # 도메인 온톨로지 스키마 정의 & 검증
├── 02_extract_lpg_baseline.py     # 기초 프롬프트 기반 자유 추출 (파편화 비교용)
├── 03_extract_lpg_production.py   # build_production_lpg(): 19노드 · 310관계 정규화 JSON 생성
└── 04_visualize_demo.py           # main(): Master-Slave 인터랙티브 KG(한글 Rule-Based + Cypher)
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
python chapters/ch10_ontology_and_lpg_extraction/03_extract_lpg_production.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (LPG 온톨로지 스키마 & 정규화 실행)**:
  > "`01_lpg_schema.py`와 `03_extract_lpg_production.py`를 실행해 `lpg_knowledge_graph.json`의 인간(13)·혈귀(6) 노드와 24종 관계 통계를 요약해줘."

- **프롬프트 예시 2 (기초 자유 추출 vs 프로덕션 정규화 비교)**:
  > "`02_extract_lpg_baseline.py`와 `03_extract_lpg_production.py`의 출력 차이를 비교하고 영문/한글 별칭 통합 규칙을 설명해줘."

- **프롬프트 예시 3 (Master-Slave 지식그래프 시각화 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch10_lpg_graph.html`을 생성하고 Slave 한글 Rule-Based 검색 + 예제 3종 + Cypher 연동을 검증해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch10_ontology_and_lpg_extraction/01_lpg_schema.py
python chapters/ch10_ontology_and_lpg_extraction/02_extract_lpg_baseline.py
python chapters/ch10_ontology_and_lpg_extraction/03_extract_lpg_production.py
python chapters/ch10_ontology_and_lpg_extraction/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch10_lpg_graph.html`](../../datas/viz/ch10_lpg_graph.html) · [`docs/viz/ch10_lpg_graph.html`](../../docs/viz/ch10_lpg_graph.html)
- **Web PPT 라이브 미리보기:** [ch10_lpg_graph.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch10_lpg_graph.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 노드 19개(인간 13 · 혈귀 6)와 표준 관계 24종이 `lpg_knowledge_graph.json`에 중복 없이 정규화되었는가?
- [ ] 비표준 명칭 없이 전 구간 `인간` · `혈귀` 표준 라벨이 일관 적용되었는가?
- [ ] `ch10_lpg_graph.html` Master 캔버스에서 Slave 한글 검색 및 예제 3종 클릭 시 서브그래프와 Cypher가 즉시 반영되는가?

> **💡 실무 팁 (Production Tip):** 지식그래프 품질의 80%는 LLM 추출 프롬프트가 아니라 **사전 온톨로지 스키마(`lpg_schema.py`) + 별칭 정규화 사전**에서 결정됩니다.
