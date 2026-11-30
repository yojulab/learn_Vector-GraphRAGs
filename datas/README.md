# 공통 데이터셋 및 챕터별 데모 데이터 구성 가이드 (`datas/`)

이 디렉토리는 Ch.01 ~ Ch.18 전 과정에서 공유하는 원천·가공·평가·시각화 데이터를 관리합니다.

## 1. 디렉토리 구조
- `datas/raw/`: `documents.csv`, `documents_meta.csv`, `winemag_sample.csv`, `raw_data.json`, `raw_data_v3.json`
- `datas/processed/`: `compressed_documents.csv`, `lpg_knowledge_graph.json`, `knowledge_graph_v1~v4.json`, `statistics_v3.json`
- `datas/eval/`: `queries.csv`, `queries_meta.csv`, `queries_multihop.csv`, `queries_5types.jsonl`, `golden_qa.jsonl`
- `datas/viz/`: Ch.01 ~ Ch.18 시각화 HTML 산출물 (`ch01_*.html` ~ `ch18_*.html`)

---

## 2. 챕터별 데모 데이터 구성 및 적재 명령어

| 챕터 구간 | 필요 데이터 / DB 상태 | 데모 데이터 구성·검증 명령어 |
| :--- | :--- | :--- |
| **Ch.01** | `.env.local` 및 Docker 코어 스택 | `cp .env.local.example .env.local && python chapters/ch01_env_and_rag_architecture/01_check_env.py` |
| **Ch.02** | 인메모리 예제 벡터 (별도 적재 불필요) | `python chapters/ch02_word_sentence_vectorization/01_word_to_sentence_embedding.py` |
| **Ch.03 ~ Ch.05** | `datas/raw/documents.csv`, `compressed_documents.csv`, `datas/eval/queries.csv` | `ls -lh datas/raw/documents.csv datas/processed/compressed_documents.csv datas/eval/queries.csv` |
| **Ch.06 ~ Ch.07** | `datas/raw/documents_meta.csv`, `datas/eval/queries_meta.csv`, `queries_multihop.csv` | `ls -lh datas/raw/documents_meta.csv datas/eval/queries_meta.csv datas/eval/queries_multihop.csv` |
| **Ch.08 ~ Ch.09** | `datas/raw/raw_data_v3.json` (에피소드 청킹) | `python chapters/ch09_langgraph_agentic_vectorrag/01_prepare_unified_data.py` |
| **Ch.10** | `datas/raw/raw_data.json` → LPG JSON 생성 | `python chapters/ch10_ontology_and_lpg_extraction/03_extract_lpg_production.py` |
| **Ch.11** | Neo4j DB (`19` 노드 · `310` 관계 · `26` 벡터 인덱스) | `python chapters/ch11_graphrag_track_a_neo4j/01_ingest_neo4j.py` |
| **Ch.12** | PostgreSQL Apache AGE (`demon_slayer` 그래프 + 임베딩 테이블) | `python chapters/ch12_graphrag_track_b_apache_age/01_ingest_age.py` |
| **Ch.13** | Ch.11(Neo4j) + Ch.12(AGE) 적재 완료 상태 | `python chapters/ch13_langgraph_hybrid_graphrag_agent/01_router_and_self_healing_cypher.py` |
| **Ch.14 ~ Ch.16** | `datas/eval/queries_5types.jsonl`, `golden_qa.jsonl`, `knowledge_graph_v1~v4.json` | `python chapters/ch14_edd_golden_dataset_and_rag_metrics/01_build_golden_dataset.py && python chapters/ch14_edd_golden_dataset_and_rag_metrics/02_layer1_kg_index_audit.py` |
| **Ch.17 ~ Ch.18** | Ch.11 + Ch.12 DB 적재 + LangFuse(`obs` 프로파일 선택) | `python chapters/ch18_fastapi_mcp_serving_and_feedback_loop/02_mcp_graphdb_server.py --test` |
| **전 챕터 시각화 일괄 생성** | 위 데이터 준비 후 `datas/viz/*.html` 일괄 생성 | `for f in chapters/ch*/04_visualize_demo.py; do python "$f"; done` |
