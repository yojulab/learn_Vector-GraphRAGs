"""Ch.18 - 03: 사용자 피드백을 Golden Dataset(datas/eval/)으로 환류하는 개선 루프."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402


def append_feedback_candidate(question: str, corrected_answer: str, query_type: str = "factual") -> dict:
    """Create a structured feedback record ready for Golden Set curation."""
    record = {
        "id": f"fb_{int(datetime.now(timezone.utc).timestamp())}",
        "type": query_type,
        "question": question,
        "ground_truth": corrected_answer,
        "source": "online_feedback",
    }
    out_file = config.EVAL_DATAS_DIR / "feedback_candidates.jsonl"
    with out_file.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


if __name__ == "__main__":
    print("Feedback loop module ready. Target dir:", config.EVAL_DATAS_DIR)
