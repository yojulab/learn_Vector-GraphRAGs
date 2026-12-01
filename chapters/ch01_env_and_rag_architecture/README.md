# Ch.01 RAG 아키텍처 개요 및 풀스택 환경 구성 (`chapters/ch01_env_and_rag_architecture`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: Docker Compose 프로파일(`core`, `neo4j`, `obs`, `ollama`, `app`)로 16GB RAM 환경에서 필요한 서비스만 선택 기동한다.
- **학습 목표 2**: `ai_provider.py`의 `BaseAIProvider` 인터페이스를 이해하고 `.env.local` 설정만으로 OpenAI · Ollama · Claude · Gemini를 전환한다.
- **학습 목표 3**: `01_check_env.py`와 `02_healthcheck_stack.py`로 Python 패키지 및 PostgreSQL+AGE · Neo4j · LangFuse 연결을 즉시 진단한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 1 · RAG 본질과 벡터화 (Ch.01~03)** | `chapters/ch01_env_and_rag_architecture/` | 프로파일 기반 Docker 스택 점검 및 `.env.local` Any-AI 인터페이스 검증 | `공통 인프라 · Any-AI Base` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    ENV[".env.local (AI_PROVIDER)"] --> AI["BaseAIProvider (ai_provider.py)"]
    CHK["01_check_env.py"] --> AI
    HC["02_healthcheck_stack.py"] --> PG["PostgreSQL + Apache AGE (5432)"]
    HC --> NEO["Neo4j 5 + APOC (7687)"]
    HC --> LF["LangFuse v2 (3000)"]
    AI --> VIZ["04_visualize_demo.py -> ch01_stack_matrix.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch01_env_and_rag_architecture/
├── README.md                 # 단원 안내서 (학습 목표 · 프롬프트 · 체크리스트)
├── 01_check_env.py           # check_environment(): Python 환경, 필수 패키지, .env.local 점검
├── 02_healthcheck_stack.py   # check_tcp(), run_healthcheck(): PG/AGE, Neo4j, Ollama, LangFuse TCP 진단
└── 04_visualize_demo.py      # main(): 스택 상태 KPI · Docker 프로파일 표 · Mermaid HTML 생성
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
cp .env.local.example .env.local
cd dockers && ./run.sh --profile core --profile neo4j --profile app up -d && cd ..

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (환경 변수 및 Any-AI 프로바이더 점검)**:
  > "프로젝트 루트에서 `chapters/ch01_env_and_rag_architecture/01_check_env.py`를 실행하고 `.env.local`의 `AI_PROVIDER` 설정과 설치된 패키지 상태를 표로 요약해줘."

- **프롬프트 예시 2 (Docker 풀스택 컨테이너 헬스체크)**:
  > "`02_healthcheck_stack.py`를 실행해 PostgreSQL(5432), Neo4j(7687), Ollama(11434), LangFuse(3000) 포트 연결 상태를 점검하고 DOWN인 서비스 기동 명령어를 안내해줘."

- **프롬프트 예시 3 (스택 아키텍처 시각화 리포트 생성)**:
  > "`04_visualize_demo.py`를 실행해 `datas/viz/ch01_stack_matrix.html`을 생성하고 현재 활성 AI 모델과 프로파일 구성을 요약해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch01_env_and_rag_architecture/01_check_env.py
python chapters/ch01_env_and_rag_architecture/02_healthcheck_stack.py
python chapters/ch01_env_and_rag_architecture/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch01_stack_matrix.html`](../../datas/viz/ch01_stack_matrix.html) · [`docs/viz/ch01_stack_matrix.html`](../../docs/viz/ch01_stack_matrix.html)
- **Web PPT 라이브 미리보기:** [ch01_stack_matrix.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch01_stack_matrix.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] 루트 `.env.local`에 `AI_PROVIDER`, `LLM_MODEL`, `EMBEDDING_MODEL`이 설정되어 있는가?
- [ ] `01_check_env.py`와 `02_healthcheck_stack.py`가 에러 없이 실행되는가?
- [ ] `04_visualize_demo.py`로 `datas/viz/ch01_stack_matrix.html`이 생성되었는가?

> **💡 실무 팁 (Production Tip):** 16GB RAM 노트북에서는 `dockers/run.sh --profile core`로 PostgreSQL+AGE부터 시작하고, Ch.11 진입 시 `--profile neo4j`를 추가하면 메모리 부담 없이 실습할 수 있습니다.
