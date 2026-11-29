"""Ch.14 - 01: 5종 질의(사실·필터·멀티홉·집계·답변불가) Golden Dataset 로더 및 검증."""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402

REQUIRED_TYPES = {"factual", "filtered", "multihop", "aggregation", "unanswerable"}


def load_golden_dataset(path: Path | None = None) -> list[dict]:
    """Load JSONL golden dataset and validate 5 query types coverage."""
    target = path or (config.EVAL_DATAS_DIR / "queries_5types.jsonl")
    records: list[dict] = []
    with target.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def summarize_golden_dataset(records: list[dict]) -> dict[str, object]:
    """Return distribution and missing query types."""
    counts = Counter(r.get("type") or r.get("query_type") for r in records)
    missing = sorted(REQUIRED_TYPES - set(counts.keys()))
    return {
        "total": len(records),
        "distribution": dict(counts),
        "missing_types": missing,
        "is_complete": len(missing) == 0,
    }


if __name__ == "__main__":
    data = load_golden_dataset()
    print("=== [Ch.14] Golden Dataset Summary ===")
    print(json.dumps(summarize_golden_dataset(data), ensure_ascii=False, indent=2))
