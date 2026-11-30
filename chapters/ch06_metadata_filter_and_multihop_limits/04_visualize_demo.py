"""Ch.06 시각화: 1-Hop vs 2-Hop 멀티홉 단절 시각화 (VectorRAG 한계)."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    mh_df = pd.read_csv(config.EVAL_DATAS_DIR / "queries_multihop.csv")
    q = mh_df.iloc[0]
    rows = [[q["query_id"], q["query_text"], q["hop1_relevant_ids"], q["hop2_relevant_ids"]]]
    visualizer.render_cli_table("Ch.06 Multihop Failure Gap", ["ID", "Query", "1-Hop (Found)", "2-Hop (Vector Misses)"], rows)

    mermaid = f"""flowchart LR
  Q["질의: {q['query_text'][:22]}..."] --> H1["1-Hop: {q['hop1_relevant_ids']}"]
  H1 -. "단일 벡터 검색 단절 (Graph 탐색 필요)" .-> H2["2-Hop 정답: {q['hop2_relevant_ids']}"]
  style H2 fill:#7f1d1d,stroke:#f87171"""
    out = visualizer.save_mermaid_html("ch06_multihop_gap.html", "Ch.06 1-Hop vs 2-Hop 멀티홉 검색 단절", mermaid, "단일 벡터 유사도 검색으로는 2-Hop 연결 문서를 놓치는 구조를 시각화합니다.")
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
