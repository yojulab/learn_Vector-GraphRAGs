"""Ch.13 - 01: 질문 의도 동적 라우터 및 Cypher Self-Healing 모듈."""

from __future__ import annotations

import re
from typing import Literal

RouteType = Literal["vector", "graph", "hybrid", "abstain"]


def route_query(query: str) -> RouteType:
    """Route query to vector, graph, hybrid, or abstain."""
    q = query.strip()
    if any(kw in q for kw in ("2026년", "서울", "스마트폰", "방문 일정")):
        return "abstain"
    has_graph = any(kw in q for kw in ("스승", "제자", "관계", "몇 명", "집계", "빈도", "연결"))
    has_filter = bool(re.search(r"\d+\s*화", q)) or "에피소드" in q
    if has_graph and has_filter:
        return "hybrid"
    if has_graph:
        return "graph"
    return "vector"


def self_heal_cypher(cypher: str, error_msg: str) -> str:
    """Apply deterministic repairs to common Cypher syntax/schema issues."""
    repaired = cypher.strip()
    if "LIMIT" not in repaired.upper():
        repaired = f"{repaired.rstrip(';')} LIMIT 25"
    if "Relationship" in error_msg or "type" in error_msg.lower():
        repaired = re.sub(r"-\[:([a-z_]+)\]->", lambda m: f"-[:{m.group(1).upper()}]->", repaired)
    return repaired


if __name__ == "__main__":
    samples = [
        "카마도 탄지로가 사용하는 호흡은?",
        "탄지로의 스승 우로코다키의 또 다른 제자는?",
        "나타구모산 에피소드에서 루이와 싸운 인물들의 관계는?",
        "탄지로의 2026년 서울 방문 일정은?",
    ]
    for s in samples:
        print(f"Query: {s} -> Route: {route_query(s)}")
    print("Healed Cypher:", self_heal_cypher("MATCH (a)-[:fights]->(b) RETURN a, b", "Relationship type"))
