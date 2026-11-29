"""Ch.15 - 02: Layer 3 LangGraph Trajectory 일치율 검증."""

from __future__ import annotations


def evaluate_trajectory(expected_route: str, actual_nodes: list[str]) -> dict[str, object]:
    """Verify whether executed LangGraph nodes match expected route."""
    route_to_node = {
        "vector": "vector_search",
        "graph": "cypher_search",
        "hybrid": "hybrid_fusion",
        "abstain": "abstain_response",
    }
    expected_node = route_to_node.get(expected_route, "")
    matched = expected_node in actual_nodes
    return {
        "expected_route": expected_route,
        "expected_node": expected_node,
        "actual_nodes": actual_nodes,
        "matched": matched,
    }


if __name__ == "__main__":
    cases = [
        ("vector", ["classify", "vector_search", "generate"]),
        ("graph", ["classify", "cypher_search", "self_heal", "generate"]),
        ("abstain", ["classify", "abstain_response"]),
    ]
    results = [evaluate_trajectory(r, nodes) for r, nodes in cases]
    accuracy = sum(1 for r in results if r["matched"]) / len(results)
    print(f"Trajectory Match Rate: {accuracy:.2%}")
