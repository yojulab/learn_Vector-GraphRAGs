"""Ch.03 - 01: 4종 청킹 전략별 청크 수 및 문맥 보존 비교 (documents.csv 기반)."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import pandas as pd  # noqa: E402
from langchain_text_splitters import RecursiveCharacterTextSplitter  # noqa: E402

import config  # noqa: E402  # loads .env.local centrally

STRATEGIES = [
    ("1. 고정 미세 (No Overlap)", 60, 0, ["\n\n", "\n", " ", ""]),
    ("2. 소형 슬라이딩 (Small+Overlap)", 80, 15, ["\n\n", "\n", " ", ""]),
    ("3. 중형 균형 (Medium+Overlap)", 150, 30, ["\n\n", "\n", " ", ""]),
    ("4. 문장 경계 보존 (Sentence-Aware)", 120, 20, [". ", "! ", "? ", "\n\n", "\n", " "]),
]


def run_chunking_comparison() -> list[dict]:
    """Run all 4 chunking strategies across documents.csv."""
    docs_df = pd.read_csv(config.RAW_DATAS_DIR / "documents.csv")
    results = []
    for name, size, overlap, seps in STRATEGIES:
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=size,
            chunk_overlap=overlap,
            separators=seps,
        )
        chunks = splitter.create_documents(
            docs_df["content"].tolist(),
            metadatas=docs_df[["doc_id", "title"]].to_dict("records"),
        )
        avg_len = sum(len(c.page_content) for c in chunks) / max(1, len(chunks))
        results.append(
            {
                "strategy": name,
                "chunk_size": size,
                "overlap": overlap,
                "total_chunks": len(chunks),
                "avg_length": round(avg_len, 1),
            }
        )
    return results


if __name__ == "__main__":
    print("=== [Ch.03] 4종 청킹 전략 비교 ===")
    for row in run_chunking_comparison():
        print(
            f" - {row['strategy']}: size={row['chunk_size']}, overlap={row['overlap']} "
            f"-> {row['total_chunks']} chunks (avg {row['avg_length']} chars)"
        )
