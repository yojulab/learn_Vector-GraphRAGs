"""Ch.07 - 03: 근거 인용(Citation Grounding) 및 할루시네이션 억제 패턴."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass
class SourceChunk:
    chunk_id: str
    title: str
    content: str


def build_grounded_prompt(query: str, chunks: list[SourceChunk]) -> str:
    """Construct a strict citation-enforcing RAG prompt."""
    context_lines = [
        f"[{c.chunk_id}] ({c.title}): {c.content}" for c in chunks
    ]
    context_block = "\n".join(context_lines)
    return (
        "당신은 제공된 근거 문서만을 기반으로 답변하는 RAG 어시스턴트입니다.\n"
        "규칙:\n"
        "1. 모든 핵심 주장 뒤에 반드시 [chunk_id] 형식으로 출처를 인용하세요.\n"
        "2. 근거에 없는 내용은 추측하지 말고 '제공된 문서에서 확인할 수 없습니다.'라고 답하세요.\n\n"
        f"### 근거 문서\n{context_block}\n\n"
        f"### 질문\n{query}\n\n"
        "### 답변\n"
    )


def verify_citations(answer: str, valid_ids: set[str]) -> dict[str, object]:
    """Verify that all cited [chunk_id] markers exist in retrieved chunks."""
    cited = set(re.findall(r"\[([A-Za-z0-9_\-]+)\]", answer))
    invalid = cited - valid_ids
    return {
        "cited_ids": sorted(cited),
        "invalid_ids": sorted(invalid),
        "has_citation": len(cited) > 0,
        "is_valid": len(cited) > 0 and len(invalid) == 0,
    }


if __name__ == "__main__":
    sample_chunks = [
        SourceChunk("ep1_01", "1화 잔혹", "카마도 탄지로는 토미오카 기유를 만나 우로코다키 사콘지를 소개받았다."),
        SourceChunk("ep3_02", "3화 사비토와 마코모", "탄지로는 사비토와 마코모의 도움으로 큰 바위를 베고 최종 선별에 참가했다."),
    ]
    prompt = build_grounded_prompt("탄지로를 최종 선별 전에 도운 인물은?", sample_chunks)
    mock_answer = "탄지로는 사비토와 마코모의 도움을 받아 큰 바위를 베었습니다 [ep3_02]."
    result = verify_citations(mock_answer, {c.chunk_id for c in sample_chunks})
    print("Prompt length:", len(prompt))
    print("Citation verification:", result)
