# Ch.12 GraphRAG Track B: PostgreSQL Apache AGE + In-DB Vector (v4) (`chapters/ch12_graphrag_track_b_apache_age`)

## 1. 단원 학습 목표 & 6 Parts 아키텍처 위치

- **학습 목표 1**: `01_ingest_age.py`(`init_age_schema`, `ingest_lpg_to_age`)로 PostgreSQL 내 `demon_slayer` AGE 그래프와 임베딩 테이블을 적재한다.
- **학습 목표 2**: `02_opencypher_with_sql.py`와 `common_age.py`(`parse_agtype`)로 SQL 쿼리 안에서 `cypher()` 함수를 실행한다.
- **학습 목표 3**: `03_indb_pgvector_hybrid.py`의 `cosine_similarity(float8[], float8[])` SQL UDF로 별도 VectorDB 없이 **v4 통합 하이브리드 검색**을 구현한다.

| Part | 위치 | 본 단원 역할 | 대상 트랙 / 버전 |
| :--- | :--- | :--- | :--- |
| **Part 4 · LPG 온톨로지 & Dual-Track GraphRAG (Ch.10~13)** | `chapters/ch12_graphrag_track_b_apache_age/` | 전용 GraphDB 없이 단일 PostgreSQL 내부에 openCypher 그래프(`demon_slayer`)와 벡터 검색을 통합 | `Track B · Apache AGE v4` |

---

## 2. 아키텍처 / 파이프라인 다이어그램 (Mermaid)

```mermaid
flowchart LR
    LPG["lpg_knowledge_graph.json"] --> ING["01_ingest_age.py (init_age_schema)"]
    ING --> AGE["Apache AGE: cypher('demon_slayer', ...)"]
    ING --> VEC["PG Vector Table + cosine_similarity() UDF"]
    AGE --> SQL["02/03: SQL + openCypher Join (v4)"]
    VEC --> SQL
    SQL --> VIZ["04_visualize_demo.py -> ch12_age_unified.html"]
```

---

## 3. 디렉터리 및 소스 파일 구조

```text
ch12_graphrag_track_b_apache_age/
├── README.md                     # 단원 안내서
├── common_age.py                 # get_age_connection(), escape_cypher_str(), parse_agtype(), AGEEmbedder
├── 01_ingest_age.py              # init_age_schema(), ingest_lpg_to_age(): AGE + PG 테이블 동시 적재
├── 02_opencypher_with_sql.py     # test_basic_opencypher(): SQL 내 openCypher 탐색
├── 03_indb_pgvector_hybrid.py    # search_nodes_by_vector(), search_relationships_by_vector() (v4)
└── 04_visualize_demo.py          # main(): 3-Tier 단일 PostgreSQL 통합 구조 + 하이브리드 SQL 예시 HTML
```

---

## 4. 실습 방식 & 사용자 입력 프롬프트 예시 (AI CLI)

### 4.1 실습 절차 (저장소 루트에서 실행 또는 AI CLI 접속)

```bash
# 저장소 루트에서 통합 환경(.env.local) 활성화 후 실습
cd dockers && ./run.sh --profile core up -d && cd ..
python chapters/ch12_graphrag_track_b_apache_age/01_ingest_age.py

# AI CLI 접속 (루트/단원 지침 자동 참조)
claude   # 또는 agy / codex
```

### 4.2 사용자 입력 프롬프트 예시 (3선)

- **프롬프트 예시 1 (Apache AGE 스키마 & 데이터 적재)**:
  > "`01_ingest_age.py`를 실행해 PostgreSQL 내 `demon_slayer` 그래프와 임베딩 테이블 적재 결과를 확인해줘."

- **프롬프트 예시 2 (In-DB openCypher + Vector 하이브리드)**:
  > "`02_opencypher_with_sql.py`와 `03_indb_pgvector_hybrid.py`를 실행하고 `parse_agtype()`과 `cosine_similarity()` UDF 동작을 설명해줘."

- **프롬프트 예시 3 (Track B 구조 시각화 생성)**:
  > "`04_visualize_demo.py`를 실행해 `ch12_age_unified.html`을 생성하고 Neo4j(v3) 대비 인프라 장점을 요약해줘."

### 4.3 참고용 직접 실행 명령어 & 시각화 산출물

```bash
python chapters/ch12_graphrag_track_b_apache_age/01_ingest_age.py
python chapters/ch12_graphrag_track_b_apache_age/02_opencypher_with_sql.py
python chapters/ch12_graphrag_track_b_apache_age/03_indb_pgvector_hybrid.py
python chapters/ch12_graphrag_track_b_apache_age/04_visualize_demo.py
```

- **로컬 시각화 결과 파일:** [`ch12_age_unified.html`](../../datas/viz/ch12_age_unified.html) · [`docs/viz/ch12_age_unified.html`](../../docs/viz/ch12_age_unified.html)
- **Web PPT 라이브 미리보기:** [ch12_age_unified.html](https://yojulab.github.io/learn_Vector-GraphRAGs/viz/ch12_age_unified.html)

---

## 5. 핵심 체크리스트 & 실무 팁

- [ ] PostgreSQL(`core` 프로파일) 안에 `demon_slayer` AGE 그래프와 임베딩 테이블이 공존하는가?
- [ ] `parse_agtype()`이 AGE 반환 값(`::vertex`/`::edge`)을 깔끔하게 파싱하는가?
- [ ] `datas/viz/ch12_age_unified.html`에서 Track A vs Track B 비교 및 SQL 예시가 정상 출력되는가?

> **💡 실무 팁 (Production Tip):** 이미 PostgreSQL을 메인 RDB로 운영 중인 기업 환경에서는 Track B(Apache AGE + pgvector)를 선택하면 **추가 DB 운영 비용, 데이터 동기화 지연, 트랜잭션 불일치**를 모두 제거할 수 있습니다.
