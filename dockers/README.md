# Docker 인프라 스택 가이드 (`dockers/`)

로컬 PC 사양(RAM 16GB 기준)을 고려하여 **챕터 진행에 필요한 서비스만 프로파일(`--profile`)로 선택 기동**합니다.

## 프로파일별 실행 명령

```bash
cd dockers

# PART 1~3 (Ch.01~09): PostgreSQL (pgvector + Apache AGE) 경량 코어
./run.sh --profile core up -d

# PART 4 Track A (Ch.11, 13): Neo4j 추가
./run.sh --profile core --profile neo4j up -d

# PART 5~6 (Ch.14~18): LangFuse 관측성 대시보드 추가
./run.sh --profile core --profile neo4j --profile obs up -d

# 선택 사항: 로컬 LLM/임베딩(Ollama) 서버
./run.sh --profile ollama up -d

# 전체 중지
./run.sh --profile all down
```

## 트러블슈팅
- **포트 충돌 (`5432`, `7474`, `7687`, `3000`, `11434`)**: 기존 로컬 DB/Ollama 프로세스를 중지하거나 `dockers/.env.docker`의 포트를 변경하세요.
- **초기화 스크립트 재적용**: 볼륨을 초기화하려면 `./run.sh --profile all down -v` 후 재기동하세요.
