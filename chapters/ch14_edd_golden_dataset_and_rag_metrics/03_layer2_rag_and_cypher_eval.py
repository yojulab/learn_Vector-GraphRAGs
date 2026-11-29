"""Ch.14 - 03: Layer 2 RAG(Precision/Recall/Faithfulness) 및 Text2Cypher 정확도 측정."""

from __future__ import annotations

import re


def compute_precision_recall(retrieved_ids: list[str], relevant_ids: set[str]) -> dict[str, float]:
    """Compute Precision@K and Recall@K."""
    if not retrieved_ids:
        return {"precision": 0.0, "recall": 0.0}
    hits = sum(1 for doc_id in retrieved_ids if doc_id in relevant_ids)
    precision = hits / len(retrieved_ids)
    recall = hits / len(relevant_ids) if relevant_ids else 0.0
    return {"precision": round(precision, 4), "recall": round(recall, 4)}


def compute_faithfulness(answer: str, contexts: list[str]) -> float:
    """Approximate token-overlap faithfulness between answer and retrieved contexts."""
    ans_tokens = set(re.findall(r"[가-힣A-Za-z0-9]+", answer.lower()))
    ctx_tokens = set(re.findall(r"[가-힣A-Za-z0-9]+", " ".join(contexts).lower()))
    if not ans_tokens:
        return 0.0
    return round(len(ans_tokens & ctx_tokens) / len(ans_tokens), 4)


def check_cypher_syntax(cypher: str) -> bool:
    """Check basic read-only Cypher syntax structure."""
    upper = cypher.strip().upper()
    return ("MATCH" in upper or "CALL" in upper) and "RETURN" in upper


if __name__ == "__main__":
    pr = compute_precision_recall(["ep1", "ep3", "ep4"], {"ep3", "ep5"})
    faith = compute_faithfulness("탄지로는 사비토의 도움을 받았다", ["탄지로는 사비토와 마코모의 도움을 받았다."])
    print("Layer 2 Metrics ->", {"pr": pr, "faithfulness": faith, "cypher_valid": check_cypher_syntax("MATCH (n) RETURN n LIMIT 5")})
