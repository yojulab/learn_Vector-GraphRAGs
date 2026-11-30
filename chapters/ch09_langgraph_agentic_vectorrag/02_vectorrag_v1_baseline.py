"""Ch.09 - 02: VectorRAG v1 Baseline (단순 키워드/임베딩 Top-K 기준선)."""

from __future__ import annotations

import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import importlib.util  # noqa: E402


def _load_prep():
    spec = importlib.util.spec_from_file_location(
        "prep",
        Path(__file__).resolve().parent / "01_prepare_unified_data.py",
    )
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


BILINGUAL_ALIASES = {
    "탄지로": "tanjiro kamado",
    "카마도": "kamado",
    "네즈코": "nezuko",
    "기유": "giyu tomioka",
    "토미오카": "tomioka",
    "우로코다키": "urokodaki sakonji",
    "사비토": "sabito",
    "마코모": "makomo",
    "무잔": "muzan kibutsuji",
    "루이": "rui",
    "물의": "water",
    "호흡": "breathing",
    "선별": "final selection",
}


def _tokenize(text: str) -> Counter[str]:
    expanded = text.lower()
    for ko, en in BILINGUAL_ALIASES.items():
        if ko in expanded:
            expanded = f"{expanded} {en}"
    return Counter(re.findall(r"[가-힣A-Za-z0-9]+", expanded))


def _cosine_bow(a: Counter[str], b: Counter[str]) -> float:
    common = set(a) & set(b)
    num = sum(a[k] * b[k] for k in common)
    den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0.0


class VectorRAGBaselineV1:
    """Lightweight offline-capable v1 baseline retriever."""

    def __init__(self) -> None:
        prep = _load_prep()
        self.chunks = prep.chunk_episodes(prep.load_unified_episodes())
        self.vectors = [_tokenize(c["text"] + " " + c["title"]) for c in self.chunks]

    def query(self, question: str, top_k: int = 3) -> dict:
        q_vec = _tokenize(question)
        scored = [
            (_cosine_bow(q_vec, vec), chunk)
            for vec, chunk in zip(self.vectors, self.chunks)
        ]
        scored.sort(key=lambda x: x[0], reverse=True)
        top = [c for score, c in scored[:top_k] if score > 0]
        if not top:
            return {"version": "v1", "answer": "관련 문서를 찾지 못했습니다.", "contexts": []}
        snippet = top[0]["text"][:180]
        return {
            "version": "v1",
            "answer": f"[v1 Baseline] {top[0]['title']}: {snippet}",
            "contexts": top,
        }


if __name__ == "__main__":
    rag = VectorRAGBaselineV1()
    print(rag.query("카마도 탄지로 물의 호흡")["answer"])
