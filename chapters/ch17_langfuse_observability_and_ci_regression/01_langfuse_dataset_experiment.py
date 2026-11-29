"""Ch.17 - 01: LangFuse 데이터셋 실험 및 버전별 트레이싱 연동."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402


def create_langfuse_client():
    """Initialize LangFuse client safely if server and keys are configured."""
    try:
        from langfuse import Langfuse

        return Langfuse(
            public_key=config.LANGFUSE_PUBLIC_KEY,
            secret_key=config.LANGFUSE_SECRET_KEY,
            host=config.LANGFUSE_HOST,
        )
    except Exception as exc:
        print(f"[WARN] LangFuse client unavailable: {exc}")
        return None


if __name__ == "__main__":
    client = create_langfuse_client()
    print("LangFuse Host:", config.LANGFUSE_HOST)
    print("Client initialized:", client is not None)
