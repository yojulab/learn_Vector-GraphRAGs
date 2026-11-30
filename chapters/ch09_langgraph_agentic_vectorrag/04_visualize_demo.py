"""Ch.09 시각화: VectorRAG v1(Baseline) vs v2(Metadata+CRAG) 한글 Side-by-Side 비교."""

from __future__ import annotations

import html
import importlib.util
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def _load(fname: str):
    spec = importlib.util.spec_from_file_location(fname, Path(__file__).resolve().parent / fname)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def main() -> Path:
    v1 = _load("02_vectorrag_v1_baseline.py").VectorRAGBaselineV1()
    v2_agent = _load("03_vectorrag_v2_metadata_crag.py").build_v2_crag_agent()

    queries = ["1화 탄지로", "3화 사비토 마코모"]
    table_rows = []
    html_rows = []
    for q in queries:
        r1 = v1.query(q)["answer"]
        r2 = v2_agent.invoke({"question": q, "episode_filter": None, "docs": [], "grade": "", "retries": 0, "answer": ""})["answer"]
        table_rows.append([q, r1, r2])
        html_rows.append(
            f"<tr><td><b>{html.escape(q)}</b></td><td>{html.escape(r1)}</td><td class='ok'>{html.escape(r2)}</td></tr>"
        )

    visualizer.render_cli_table("Ch.09 VectorRAG v1 vs v2 한글 비교", ["질의", "v1 Baseline", "v2 Metadata+CRAG"], table_rows)
    body = f"""
    <div class="card">
      <h3>동일 질의에 대한 v1(단순 벡터) vs v2(메타데이터 필터 + CRAG) 한글 응답 비교</h3>
      <table>
        <tr><th>질의</th><th>v1 Baseline</th><th>v2 Metadata + CRAG</th></tr>
        {"".join(html_rows)}
      </table>
    </div>"""
    out = visualizer.save_html_card("ch09_v1_vs_v2.html", "Ch.09 VectorRAG v1 vs v2 비교 패널 (한글)", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
