# 동일 예제 비교 설계서 (`BENCHMARK_SPEC.md`)

## 1. 듀얼 데이터셋 전략
| 용도 | 파일 경로 | 스키마 핵심 필드 | 활용 챕터 |
| :--- | :--- | :--- | :--- |
| **강의용 (에피소드 JSON)** | `datas/raw/raw_data.json` | `episode_id`, `title`, `summary`, `characters`, `locations` | `ch09` ~ `ch18` |
| **출판용 (저작권 안전 와인 CSV)** | `datas/raw/winemag_sample.csv` / `documents_meta.csv` | `country`, `variety`, `points`, `price`, `description` | `ch03`, `ch06`, `ch09` |

## 2. 5종 질의 규격 (`datas/eval/queries_5types.jsonl`)
1. `factual` (단일 사실형): 특정 인물/와인의 단일 속성 조회 (VectorRAG v1 강점)
2. `filtered` (메타데이터 필터형): 시즌/가격/평점 조건부 검색 (VectorRAG v2 강점)
3. `multihop` (멀티홉 관계형): 2~3단계 관계 추론 (GraphRAG v3/v4 필수)
4. `aggregation` (집계/카운트형): 전체 등장 횟수, 평균, 최다 관계 집계 (Cypher/SQL 필수)
5. `unanswerable` (답변 불가형): 데이터셋에 근거가 없는 질문 (Hallucination 억제 검증)
