# 검색만 하는 AI는 죽었다: 환각을 끝장내는 실전 Vector · GraphRAG

> **사내 문서를 다 줬는데 AI가 거짓말하는 진짜 이유 — 감으로 고치는 RAG 노가다는 끝났다.**  
> **단순 조각 검색(v1~v2)의 붕괴부터 Neo4j(v3) · PostgreSQL Apache AGE(v4) · 4계층 평가(EDD) · Read-Only MCP 서빙까지 단 하나의 예제로 증명하는 완결편**
>
> 🔗 **웹 PPT 바로가기**: [https://yojulab.github.io/learn_Vector-GraphRAGs/](https://yojulab.github.io/learn_Vector-GraphRAGs/)  
> ([프롤로그 PPT](https://yojulab.github.io/learn_Vector-GraphRAGs/prologue.html) · [메인 강의 PPT](https://yojulab.github.io/learn_Vector-GraphRAGs/lecture.html) · [카툰 에디션 PPT](https://yojulab.github.io/learn_Vector-GraphRAGs/cartoon.html))  
> 📊 **교육 관련 정보 시트**: [Google Sheets 바로가기](https://docs.google.com/spreadsheets/d/11UWsztNUAzAsCmcY5xHck7ts5f2qiOfHCbv2g5KcCpM/edit?usp=sharing)

감으로 프롬프트와 청킹만 조정하다 실패하는 패턴을 깨고, **단어·문장 벡터화 → 하이브리드 검색 → LangGraph 기준선 → 도메인 온톨로지(LPG) & Dual-Track GraphRAG → 4계층 평가 주도 개발(EDD) → LLMOps · FastAPI · Read-Only MCP 서빙**까지 전 단원(`ch01`~`ch18`)의 실행 가능한 `.py` 코드와 인터랙티브 HTML 시각화를 제공합니다.

---

## 1. 과정 학습 목표 & 6 Parts 아키텍처 맵

- **학습 목표 1**: 단어·문장 임베딩 원리, 4종 청킹 경계, BM25+Dense RRF 하이브리드 검색을 직접 실행하고 **단일 VectorRAG가 2-Hop 멀티홉·집계 질의에서 무너지는 구조적 한계**를 체감한다.
- **학습 목표 2**: 동일한 원천 데이터(`datas/raw/`) 위에서 **v1(Baseline) → v2(Metadata+CRAG) → v3(Neo4j GraphRAG) → v4(PostgreSQL Apache AGE)** 4개 아키텍처를 구현하고 트레이드오프를 비교한다.
- **학습 목표 3**: 5종 Golden Dataset과 **4계층 EDD**(KG 감사 · RAG/Cypher 지표 · Trajectory · Position-Swap Pairwise Judge), LangFuse CI 회귀 게이트, Read-Only MCP 서버로 프로덕션 품질을 통제한다.
- **사전 필요 지식**: **DevOps** (Docker / Docker Compose) · **Prompt Engineering** · **Ontology** (LPG 노드·관계 모델링) · **LangGraph** (StateGraph · 순환 루프)

| Part | 핵심 역할 | 적용 아키텍처 / 버전 | 매핑 챕터 |
| :--- | :--- | :--- | :--- |
| **Part 1. RAG 본질과 벡터화** | 환경 격리, 의미 공간 투영, 문장 경계 청킹 & 벡터 인덱싱 | Any-AI(`.env.local`), 3D PCA, HNSW, pgvector | `ch01` ~ `ch03` |
| **Part 2. 실무형 VectorRAG** | 키워드+의미 융합, 압축·필터링, 멀티홉 한계 도출 & 인용 검증 | BM25+Dense RRF, HyDE, Rerank, Self-Query, Citation | `ch04` ~ `ch07` |
| **Part 3. LangGraph 기준선** | 정적 LCEL 체인을 상태 머신·순환 복구 루프로 전환 | StateGraph, MemorySaver, **v1 Baseline vs v2 CRAG** | `ch08` ~ `ch09` |
| **Part 4. LPG & Dual-Track GraphRAG** | 도메인 온톨로지 정규화 및 전용 GraphDB vs RDB 통합 구현 | LPG(19노드·310간선), **v3 Neo4j**, **v4 Apache AGE**, Self-Healing | `ch10` ~ `ch13` |
| **Part 5. 4계층 EDD & 벤치마크** | 체감 평가를 배제하고 동일 데이터셋으로 v1~v4 정량 검증 | 5종 Golden Set, 가드레일, Position-Swap Judge, 스코어카드 | `ch14` ~ `ch16` |
| **Part 6. LLMOps & 프로덕션 서빙** | 관측성·회귀 차단 게이트, REST/MCP 서빙 & 온라인 피드백 환류 | LangFuse, CI Gate, Playwright E2E, FastAPI, Read-Only MCP | `ch17` ~ `ch18` |

---

## 2. 통합 아키텍처 다이어그램 (Mermaid)

```mermaid
flowchart TB
    ENV[".env.local + BaseAIProvider (Any-AI: Ollama · OpenAI · Claude · Gemini)"]
    subgraph P12["Part 1~2: VectorRAG 기초 & 고도화 (ch01 ~ ch07)"]
        V1["Ch.01~03: 3D 벡터화 · 4종 청킹 · HNSW/pgvector"]
        V2["Ch.04~07: BM25+Dense RRF · HyDE/압축 · 2-Hop 한계 · 인용 검증"]
    end
    subgraph P3["Part 3: LangGraph 기준선 (ch08 ~ ch09)"]
        LG["Ch.08~09: StateGraph 순환 루프 · v1 Baseline vs v2 Metadata+CRAG"]
    end
    subgraph P4["Part 4: LPG 온톨로지 & Dual-Track GraphRAG (ch10 ~ ch13)"]
        LPG["Ch.10: LPG 정규화 (인간 13 · 혈귀 6 · 24종 관계 310간선)"]
        TA["Ch.11 Track A: Neo4j 5 + APOC (v3 · 26+ HNSW)"]
        TB["Ch.12 Track B: PostgreSQL Apache AGE (v4 · In-DB Vector)"]
        HYB["Ch.13: LangGraph 의도 라우터 & Self-Healing Cypher"]
    end
    subgraph P56["Part 5~6: 4계층 EDD · LLMOps · 서빙 (ch14 ~ ch18)"]
        EDD["Ch.14~16: 5종 Golden Set · Position-Swap Judge · v1~v4 벤치마크"]
        OPS["Ch.17~18: LangFuse CI 게이트 · FastAPI · Read-Only MCP · 피드백 환류"]
    end

    ENV --> V1 --> V2 --> LG --> LPG
    LPG --> TA --> HYB
    LPG --> TB --> HYB
    HYB --> EDD --> OPS
    OPS -. "feedback_candidates.jsonl → Golden Set" .-> EDD
```

---

## 3. 챕터별 상세 구성 및 시각화 산출물 (`chapters/ch01` ~ `ch18`)

모든 챕터는 실행 가능한 `.py` 스크립트와 함께 터미널 Rich 요약표 + 인터랙티브 HTML 시각화(`04_visualize_demo.py` → `datas/viz/` · `docs/viz/`)를 제공합니다.

| 챕터 | 디렉터리 (`chapters/`) | 핵심 실습 스크립트 & 학습 내용 | 인터랙티브 시각화 (`docs/viz/`) |
| :--- | :--- | :--- | :--- |
| **Ch.01** | `ch01_env_and_rag_architecture/` | `01_check_env.py`, `02_healthcheck_stack.py` — Docker Compose 프로파일(`core`/`neo4j`/`obs`/`app`) 및 `.env.local` Any-AI 연결 점검 | [`ch01_stack_matrix.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch01_stack_matrix.html) |
| **Ch.02** | `ch02_word_sentence_vectorization/` | `01_word_to_sentence_embedding.py`, `02_similarity_metrics_calc.py`, `03_embedding_2d_3d_visual.py` — One-Hot 한계, Cosine/Dot/L2 계산, PCA 3D 의미 공간 | [`ch02_3d_vector_space.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch02_3d_vector_space.html) |
| **Ch.03** | `ch03_chunking_and_vector_indexing/` | `01_chunking_strategies.py`, `02_knn_ann_hnsw_lab.py`, `03_vector_index_pinecone_pgvector.py` — 4종 청킹(`60/0`·`80/15`·`150/30`·`120/20`) 경계 비교 및 KNN/HNSW/pgvector | [`ch03_chunk_boundaries.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch03_chunk_boundaries.html) |
| **Ch.04** | `ch04_bm25_dense_hybrid_search/` | `01_indexing_bm25.py`, `02_bm25_vs_dense.py`, `03_rrf_hybrid_fusion.py` — 키워드(BM25) + 의미(Dense) RRF 순위 융합 및 순위 역전 분석 | [`ch04_rrf_bump_chart.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch04_rrf_bump_chart.html) |
| **Ch.05** | `ch05_query_transform_rerank_compress/` | `01_hyde_query_expansion.py`, `02_reranking_experiment.py`, `03_contextual_compression.py` — HyDE 가상 문서 확장, Cross-Encoder Rerank, 문맥 압축 | [`ch05_compression_chart.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch05_compression_chart.html) |
| **Ch.06** | `ch06_metadata_filter_and_multihop_limits/` | `01_indexing_with_metadata.py`, `02_self_query_retriever.py`, `03_multihop_failure_analysis.py` — Self-Query 필터링 및 단일 VectorRAG의 2-Hop 단절 실증 | [`ch06_multihop_gap.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch06_multihop_gap.html) |
| **Ch.07** | `ch07_rag_prompting_optimization/` | `01_cot_and_fewshot.py`, `02_self_consistency_tot.py`, `03_citation_grounding.py` — CoT·Few-shot·다수결 추론 및 `[chunk_id]` 정규식 근거 인용 검증 | [`ch07_citation_grounding.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch07_citation_grounding.html) |
| **Ch.08** | `ch08_langgraph_core_patterns/` | `01_state_node_edge.py`, `02_conditional_routing_loop.py`, `03_checkpointer_memory.py` — TypedDict StateGraph, 조건부 순환 루프, MemorySaver 멀티턴 | [`ch08_langgraph_flow.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch08_langgraph_flow.html) |
| **Ch.09** | `ch09_langgraph_agentic_vectorrag/` | `01_prepare_unified_data.py`, `02_vectorrag_v1_baseline.py`, `03_vectorrag_v2_metadata_crag.py` — 26화(58청크) 기준 v1 오검색 vs v2 Metadata+CRAG 한글 비교 | [`ch09_v1_vs_v2.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch09_v1_vs_v2.html) |
| **Ch.10** | `ch10_ontology_and_lpg_extraction/` | `01_lpg_schema.py`, `02_extract_lpg_baseline.py`, `03_extract_lpg_production.py` — 인간(13)·혈귀(6) 19노드·24종 관계(310간선) LPG 정규화 및 Master-Slave 탐색기 | [`ch10_lpg_graph.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch10_lpg_graph.html) |
| **Ch.11** | `ch11_graphrag_track_a_neo4j/` | `01_ingest_neo4j.py`, `02_text2cypher.py`, `03_neo4j_metadata_vector_hybrid.py` — Track A Neo4j 5 적재, 26+ HNSW 벡터 인덱스, Text2Cypher 하이브리드(v3) | [`ch11_neo4j_subgraph.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch11_neo4j_subgraph.html) |
| **Ch.12** | `ch12_graphrag_track_b_apache_age/` | `01_ingest_age.py`, `02_opencypher_with_sql.py`, `03_indb_pgvector_hybrid.py` — Track B 단일 PostgreSQL 내 Apache AGE openCypher + In-DB Cosine UDF 통합(v4) | [`ch12_age_unified.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch12_age_unified.html) |
| **Ch.13** | `ch13_langgraph_hybrid_graphrag_agent/` | `01_router_and_self_healing_cypher.py`, `02_hybrid_agent_neo4j_v3.py`, `03_hybrid_agent_age_v4.py` — `vector/graph/hybrid/abstain` 동적 라우터 & Self-Healing Cypher | [`ch13_hybrid_router.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch13_hybrid_router.html) |
| **Ch.14** | `ch14_edd_golden_dataset_and_rag_metrics/` | `01_build_golden_dataset.py`, `02_layer1_kg_index_audit.py`, `03_layer2_rag_and_cypher_eval.py` — 5종 Golden Set 구축, Layer 1 KG 감사 & Layer 2 RAG/Cypher 평가 | [`ch14_edd_gauges.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch14_edd_gauges.html) |
| **Ch.15** | `ch15_langgraph_trajectory_and_llm_judge/` | `01_deterministic_guardrails.py`, `02_layer3_trajectory_eval.py`, `03_layer4_llm_as_a_judge.py` — 쓰기 쿼리·PII 가드레일, Trajectory 평가, Position-Swap Pairwise Judge | [`ch15_judge_heatmap.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch15_judge_heatmap.html) |
| **Ch.16** | `ch16_unified_benchmark_vector_vs_graph/` | `01_run_v1_to_v4_benchmark.py`, `02_generate_scorecard_report.py`, `03_cost_latency_tradeoff.py` — 동일 예제 v1(0.430) · v2(0.620) · v3(0.910) · v4(0.894) 정면 대결 | [`ch16_v1_to_v4_scorecard.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch16_v1_to_v4_scorecard.html) |
| **Ch.17** | `ch17_langfuse_observability_and_ci_regression/` | `01_langfuse_dataset_experiment.py`, `02_ci_regression_gate.py`, `03_e2e_playwright_verify.py` — LangFuse 실험 비교, 품질 임계치 CI 회귀 게이트, Headless E2E | [`ch17_ci_gate_waterfall.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch17_ci_gate_waterfall.html) |
| **Ch.18** | `ch18_fastapi_mcp_serving_and_feedback_loop/` | `01_fastapi_agent_server.py`, `02_mcp_graphdb_server.py`, `03_online_feedback_to_golden.py` — FastAPI Dual-Track 서빙, Read-Only MCP 6도구, 피드백→Golden Set 환류 | [`ch18_serving_dashboard.html`](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch18_serving_dashboard.html) |

---

## 4. 빠른 시작 (Quick Start) & Any-AI 실행 환경

### 4.1 환경 설정 및 Docker 프로파일 기동 (`dockers/`)

```bash
# 1. 저장소 클론 및 통합 환경 변수(.env.local) 생성
git clone -b develop https://github.com/yojulab/learn_Vector-GraphRAGs.git
cd learn_Vector-GraphRAGs
cp .env.local.example .env.local

# 2. Docker 프로파일 선택 기동 (16GB RAM 최적화)
cd dockers && ./run.sh --profile core --profile neo4j --profile app up -d

# 3. 환경 & 스택 헬스체크
python chapters/ch01_env_and_rag_architecture/01_check_env.py
python chapters/ch01_env_and_rag_architecture/02_healthcheck_stack.py
```

### 4.2 Any-AI Provider 인터페이스 (`ai_provider.py`)

`.env.local`의 `AI_PROVIDER`, `AI_API_KEY`, `LLM_MODEL`, `EMBEDDING_MODEL`만 수정하면 전 챕터(Ch.01~18) 코드 수정 없이 즉시 모델을 전환할 수 있습니다.

| `AI_PROVIDER` | 구현 클래스 | 대상 플랫폼 / 모델 예시 | 비고 |
| :--- | :--- | :--- | :--- |
| `ollama` | `OpenAICompatibleProvider` | 로컬 Ollama (`exaone-4.0`, `qwen`, `bge-m3`) | 기본 로컬 실행 |
| `openai` | `OpenAICompatibleProvider` | OpenAI / vLLM (`gpt-4o-mini`, `text-embedding-3-small`) | API Key 기반 |
| `anthropic` | `AnthropicProvider` | Claude Messages API (`claude-3-7-sonnet`) | API Key 기반 |
| `gemini` | `GeminiProvider` | Google Gemini API (`gemini-2.5-flash`) | API Key 기반 |
| `offline` | `OfflineFallbackProvider` | 결정론적 오프라인/CI 폴백 | 무키 CI 검증용 |

### 4.3 Web PPT (GitHub Pages: `docs/`)

- **배포 URL**: [https://yojulab.github.io/learn_Vector-GraphRAGs/](https://yojulab.github.io/learn_Vector-GraphRAGs/)
- **분기 덱**: [`docs/index.html`](docs/index.html) (Home) · [`docs/prologue.html`](docs/prologue.html) (프롤로그 7장) · [`docs/lecture.html`](docs/lecture.html) (메인 강의 24장) · [`docs/cartoon.html`](docs/cartoon.html) (카툰 에디션 35장) · [`docs/presenter.html`](docs/presenter.html) (발표자 창)
- **조작 단축키**: `→` / `Space` (다음) · `←` (이전) · `A` (프롤로그 키워드 공개) · `O` (전체 목차) · `P` (발표자 창) · `F` (전체 화면)

---

## 5. 설계 문서 및 핵심 체크리스트 (`docs/`, `datas/`)

- [`datas/README.md`](datas/README.md) — 챕터별 데모 데이터 구성 및 Neo4j/AGE 적재 명령어
- [`datas/viz/README.md`](datas/viz/README.md) — Ch.01 ~ Ch.18 인터랙티브 시각화 갤러리 인덱스
- [`docs/PRD.md`](docs/PRD.md) · [`docs/CURRICULUM.md`](docs/CURRICULUM.md) · [`docs/BENCHMARK_SPEC.md`](docs/BENCHMARK_SPEC.md) · [`docs/EVALUATION_RUBRIC.md`](docs/EVALUATION_RUBRIC.md) · [`docs/ARCHITECTURE_DECISION.md`](docs/ARCHITECTURE_DECISION.md)

### 과정 완료 체크리스트
- [ ] `.env.local` 설정만으로 `BaseAIProvider`가 `ollama` / `openai` / `anthropic` / `gemini` / `offline` 간 코드 수정 없이 전환되는가?
- [ ] Ch.01 ~ Ch.18 전 챕터의 `.py` 스크립트와 `04_visualize_demo.py` HTML 시각화가 정상 생성되는가?
- [ ] 동일 예제 데이터셋에서 `v1(0.430) → v2(0.620) → v3 Neo4j(0.910) / v4 Apache AGE(0.894)` 개선이 정량 확인되는가?
- [ ] Ch.17 CI 회귀 게이트(Faithfulness ≥ 0.80, Trajectory ≥ 0.85, Read-Only 1.00, 고아 노드 0%)와 Ch.18 Read-Only MCP 검증이 통과하는가?
