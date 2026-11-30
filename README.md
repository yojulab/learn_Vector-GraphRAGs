# RAG · LangGraph · GraphRAG 실무 통합 과정 (Learn Vector-GraphRAGs)

> **단어·문장 벡터화 원리부터 LangGraph 기반 VectorRAG·Dual-Track GraphRAG(Neo4j / Apache AGE), 4계층 평가(EDD), 프로덕션 서빙(FastAPI · MCP · LangFuse)까지 일관된 동일 예제로 관통하는 강의 겸 출판용 표준 레포지토리입니다.**

---

## 1. 프로젝트 핵심 특징

1. **동일 예제 종단 비교 (v1 ~ v4)**
   - **v1 (`VectorRAG Baseline`)**: 단순 청크 임베딩 + 코사인 유사도 검색
   - **v2 (`Metadata + CRAG`)**: 메타데이터 필터링 + LangGraph Self-Correction
   - **v3 (`Track A: Neo4j Hybrid GraphRAG`)**: Neo4j LPG + Text2Cypher + Vector Index 하이브리드
   - **v4 (`Track B: Apache AGE + pgvector`)**: 단일 PostgreSQL 엔진 내 OpenCypher + SQL + pgvector 통합 하이브리드
2. **평가 주도 개발 (EDD: Evaluation-Driven Development)**
   - 5종 질의(사실형 · 필터형 · 멀티홉 · 집계형 · 답변불가) Golden Dataset 기반 **4계층 검증**(KG 무결성 → RAG/Cypher 지표 → Trajectory → Pairwise LLM-as-a-Judge)
3. **프로파일 기반 경량 Docker 스택 (`dockers/`)**
   - 16GB RAM 환경에서도 챕터 진행에 따라 `core`, `neo4j`, `obs`, `ollama`, `app` 프로파일을 선택 기동

---

## 2. 빠른 시작 (Quick Start)

```bash
# 1. 통합 환경 변수 파일(.env.local) 생성 및 AI 회사·API Key·모델 설정
cp .env.local.example .env.local
# .env.local 내부에서 AI_PROVIDER(ollama/openai/anthropic/gemini), AI_API_KEY, LLM_MODEL 등 지정

# 2. Python 의존성 설치 (uv 권장)
uv sync

# 3. 인프라 기동 (PART 1~3 경량 코어 스택: PostgreSQL + pgvector + Apache AGE)
cd dockers && ./run.sh --profile core up -d

# 4. 환경 및 스택 헬스체크
python chapters/ch01_env_and_rag_architecture/01_check_env.py
python chapters/ch01_env_and_rag_architecture/02_healthcheck_stack.py
```

### Any-AI Provider 인터페이스 (`ai_provider.py`)
- 모든 챕터(`.py`)는 `BaseAIProvider` 추상 인터페이스를 상속한 프로바이더(`OpenAICompatibleProvider`, `AnthropicProvider`, `GeminiProvider`, `OfflineFallbackProvider`)를 통해 동작합니다.
- `.env.local`의 `AI_PROVIDER`, `AI_API_KEY`, `AI_BASE_URL`, `LLM_MODEL`, `EMBEDDING_MODEL`만 변경하면 코드 수정 없이 AI 회사를 전환할 수 있습니다.

---

## 3. 전체 로드맵 (6 Parts · 18 Chapters)

| Part | 챕터 | 주제 |
| :--- | :--- | :--- |
| **PART 1. RAG 본질과 벡터화** | `ch01` ~ `ch03` | 아키텍처/스택 구성, 단어·문장 벡터화 및 2D/3D 시각화, 청킹·HNSW·pgvector/Pinecone |
| **PART 2. 실무형 VectorRAG** | `ch04` ~ `ch07` | BM25+Dense RRF 하이브리드, HyDE·Rerank·문맥압축, Self-Query & 멀티홉 한계, 프롬프트 최적화 |
| **PART 3. LangGraph VectorRAG** | `ch08` ~ `ch09` | StateGraph·조건부분기·Checkpointer, 동일 예제 기반 VectorRAG v1/v2 기준선 |
| **PART 4. LPG & Dual-Track GraphRAG** | `ch10` ~ `ch13` | 온톨로지·LPG 추출/정규화, Neo4j(v3), Apache AGE(v4), 하이브리드 라우팅·Self-Healing Cypher |
| **PART 5. 평가 주도 검증 (EDD)** | `ch14` ~ `ch16` | 5종 Golden Set & Layer 1~2, 결정론적 가드레일·Trajectory·Pairwise Judge, v1~v4 통합 벤치마크 |
| **PART 6. LLMOps & 서빙** | `ch17` ~ `ch18` | LangFuse 실험·CI 회귀 게이트·Playwright E2E, FastAPI·MCP 서버·피드백 루프 |

---

## 4. 문서, 데이터 및 시각화 가이드 (`docs/`, `datas/`)

- [datas/README.md](datas/README.md) — 챕터별 데모 데이터 구성 및 적재 명령어
- [datas/viz/README.md](datas/viz/README.md) — **Ch.01 ~ Ch.18 인터랙티브 시각화 결과 갤러리 (GitHub Live Preview)**
- [PRD.md](docs/PRD.md) — 과정 및 도서 기획 요구사항 정의서
- [CURRICULUM.md](docs/CURRICULUM.md) — 5일(40h) / 3일(24h) 강의 시수표
- [BOOK_STYLE_GUIDE.md](docs/BOOK_STYLE_GUIDE.md) — 출판 전환용 5단 집필 템플릿
- [BENCHMARK_SPEC.md](docs/BENCHMARK_SPEC.md) — 동일 예제 비교 설계서(에피소드 JSON / 와인 리뷰 CSV)
- [EVALUATION_RUBRIC.md](docs/EVALUATION_RUBRIC.md) — 4계층 검증 기준표 및 Judge 루브릭
- [ARCHITECTURE_DECISION.md](docs/ARCHITECTURE_DECISION.md) — VectorRAG vs Neo4j vs Apache AGE 선정 매트릭스
