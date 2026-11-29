"""Ch.16 - 03: v1~v4 아키텍처별 비용·지연시간 트레이드오프 분석."""

from __future__ import annotations

COST_LATENCY_TABLE = [
    {"version": "v1_Naive_VectorRAG", "avg_latency_ms": 320, "tokens_per_query": 950, "multihop_accuracy": 0.25},
    {"version": "v2_Metadata_CRAG", "avg_latency_ms": 680, "tokens_per_query": 1650, "multihop_accuracy": 0.40},
    {"version": "v3_Neo4j_Hybrid", "avg_latency_ms": 840, "tokens_per_query": 2100, "multihop_accuracy": 0.92},
    {"version": "v4_ApacheAGE_pgvector", "avg_latency_ms": 790, "tokens_per_query": 1950, "multihop_accuracy": 0.88},
]


def recommend_architecture(require_multihop: bool, has_existing_postgres: bool) -> str:
    """Recommend v1~v4 based on workload and infrastructure constraints."""
    if not require_multihop:
        return "v2_Metadata_CRAG"
    return "v4_ApacheAGE_pgvector" if has_existing_postgres else "v3_Neo4j_Hybrid"


if __name__ == "__main__":
    for row in COST_LATENCY_TABLE:
        print(row)
    print("Recommended (multihop=True, postgres=True):", recommend_architecture(True, True))
