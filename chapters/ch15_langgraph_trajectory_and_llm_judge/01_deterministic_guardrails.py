"""Ch.15 - 01: 결정론적 가드레일 (읽기 전용 Cypher · 허용 스키마 · PII 마스킹)."""

from __future__ import annotations

import re

FORBIDDEN_CYPHER_KEYWORDS = ("CREATE", "MERGE", "DELETE", "DETACH", "SET", "REMOVE", "DROP")


def validate_readonly_cypher(cypher: str) -> tuple[bool, str]:
    """Ensure generated Cypher contains no mutating clauses."""
    upper = cypher.upper()
    for kw in FORBIDDEN_CYPHER_KEYWORDS:
        if re.search(rf"\b{kw}\b", upper):
            return False, f"Forbidden write keyword detected: {kw}"
    return True, "OK"


def mask_pii(text: str) -> str:
    """Mask Korean phone numbers and email addresses before logging/LLM calls."""
    text = re.sub(r"01[0-9]-\d{3,4}-\d{4}", "[PHONE_MASKED]", text)
    text = re.sub(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "[EMAIL_MASKED]", text)
    return text


if __name__ == "__main__":
    print("Read-only check (safe):", validate_readonly_cypher("MATCH (n:인간) RETURN n.name LIMIT 10"))
    print("Read-only check (unsafe):", validate_readonly_cypher("MATCH (n) DETACH DELETE n"))
    print("PII mask:", mask_pii("문의: 010-1234-5678 / admin@example.com"))
