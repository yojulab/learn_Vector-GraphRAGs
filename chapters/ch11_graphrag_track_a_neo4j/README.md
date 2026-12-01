# Ch.11 GraphRAG Track A: Neo4j 5 + Text2Cypher + Vector Hybrid (v3) (`chapters/ch11_graphrag_track_a_neo4j`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_ingest_neo4j.py`로 `lpg_knowledge_graph.json`의 19노드 · 310관계 · 26+ HNSW 벡터 인덱스를 Neo4j 5에 적재한다.
- **학습 목표 2**: `02_text2cypher.py`로 자연어를 Cypher 쿼리로 변환해 실행하고 `<think>` 태그 정제(`CleanOpenAILLM`)를 적용한다.
- **학습 목표 3**: `03_neo4j_metadata_vector_hybrid.py`로 벡터 유사도와 그래프 패턴 매칭을 결합한 **v3 Hybrid GraphRAG**를 구현한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 4 · LPG 온톨로지 & Dual-Track GraphRAG (Ch.10~13)** | `chapters/ch11_graphrag_track_a_neo4j/` | 정규화된 LPG 데이터를 Neo4j 5에 적재하고 26+ HNSW 벡터 인덱스와 Text2Cypher를 결합 | `Track A · Neo4j v3` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    LPG["lpg_knowledge_graph.json"] --> ING["01_ingest_neo4j.py (19노드 · 310관계 · 26+ HNSW)"]
    ING --> T2C["02_text2cypher.py: run_text2cypher()"]
    ING --> HYB["03_neo4j_metadata_vector_hybrid.py (v3 Hybrid)"]
    HYB --> VIZ["04_visualize_demo.py -> ch11_neo4j_subgraph.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch11_graphrag_track_a_neo4j/
├── README.md                            # 단원 안내서
├── common_neo4j.py                      # get_neo4j_driver(), CleanOpenAILLM, Neo4jEmbedder
├── 01_ingest_neo4j.py                   # Neo4j 5 LPG 적재 및 26+ HNSW 벡터 인덱스 생성
├── 02_text2cypher.py                    # run_text2cypher(): 순수 Text2Cypher 에이전트
├── 03_neo4j_metadata_vector_hybrid.py   # classify_query_type(), 하이브리드 v3 파이프라인
└── 04_visualize_demo.py                 # main(): Track A 관계 분포 · 서브그래프 통계 차트 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
cd dockers && ./run.sh --profile neo4j up -d && cd ..
python chapters/ch11_graphrag_track_a_neo4j/01_ingest_neo4j.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (Neo4j 적재 및 26+ HNSW 인덱스 확인)**:
  > "`01_ingest_neo4j.py`를 실행해 Neo4j에 적재된 노드(인간 13 · 혈귀 6), 관계(310), 벡터 인덱스 목록을 검증해줘."

- **프롬프트 예시 2 (Text2Cypher & Think 태그 정제 실행)**:
  > "`02_text2cypher.py`를 실행해 자연어 질문이 Cypher로 변환되는 과정과 `CleanOpenAILLM`의 역할을 설명해줘."

- **프롬프트 예시 3 (Track A v3 하이브리드 & 시각화)**:
  > "`03_neo4j_metadata_vector_hybrid.py`와 `04_visualize_demo.py`를 실행해 `ch11_neo4j_subgraph.html`을 생성해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch11_graphrag_track_a_neo4j/01_ingest_neo4j.py
python chapters/ch11_graphrag_track_a_neo4j/02_text2cypher.py
python chapters/ch11_graphrag_track_a_neo4j/03_neo4j_metadata_vector_hybrid.py
python chapters/ch11_graphrag_track_a_neo4j/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch11_neo4j_subgraph.html`](../../datas/viz/ch11_neo4j_subgraph.html) · [`docs/viz/ch11_neo4j_subgraph.html`](../../docs/viz/ch11_neo4j_subgraph.html)
- **Web PPT 라이브 미리보기:** [ch11_neo4j_subgraph.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch11_neo4j_subgraph.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] Neo4j 컨테이너(`bolt://localhost:7687`)에 19노드 · 310관계 및 HNSW 인덱스가 정상 적재되었는가?
- [ ] `CleanOpenAILLM`이 추론 모델의 `<think>...</think>` 블록을 제거해 Cypher 파싱 오류를 막는지 확인했는가?
- [ ] `datas/viz/ch11_neo4j_subgraph.html`에 관계 분포 통계가 정상 렌더링되는가?

> **💡 실무 팁 (Production Tip):** 추론 특화 소형 LLM(`exaone`, `deepseek-r1`, `qwen3` 등)을 Text2Cypher에 쓸 때는 반드시 `<think>` 태그 스트립과 마크다운 펜스 제거 후처리를 거쳐야 런타임 문법 오류를 막을 수 있습니다.
