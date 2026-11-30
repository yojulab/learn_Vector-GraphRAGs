"""Ch.09 - 01: 동일 예제 통합 데이터(에피소드 JSON) 정제 및 청킹 준비."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402


def load_unified_episodes() -> list[dict]:
    """Load unified raw episode JSON from datas/raw/."""
    for fname in ("raw_data_v3.json", "raw_data.json"):
        path = config.RAW_DATAS_DIR / fname
        if path.exists():
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                return data.get("episodes", [data])
    return []


def chunk_episodes(episodes: list[dict], chunk_size: int = 400, overlap: int = 50) -> list[dict]:
    """Split episode summaries into overlapping chunks with metadata."""
    chunks: list[dict] = []
    for idx, ep in enumerate(episodes, start=1):
        title = ep.get("title", f"Episode {idx}")
        text = (
            ep.get("synopsis")
            or ep.get("summary")
            or ep.get("content")
            or ep.get("text")
            or json.dumps(ep, ensure_ascii=False)
        )
        ep_num = ep.get("episode_num") or ep.get("episode_overall") or idx
        start = 0
        part = 0
        while start < len(text):
            end = start + chunk_size
            chunks.append(
                {
                    "chunk_id": f"ep{ep_num}_p{part}",
                    "episode_num": ep_num,
                    "title": title,
                    "text": text[start:end],
                    "metadata": {"episode_num": ep_num, "title": title},
                }
            )
            if end >= len(text):
                break
            start = max(0, end - overlap)
            part += 1
    return chunks


if __name__ == "__main__":
    episodes = load_unified_episodes()
    chunks = chunk_episodes(episodes)
    print(f"Loaded episodes: {len(episodes)}, Generated chunks: {len(chunks)}")
