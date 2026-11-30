"""Ch.09 시각화: VectorRAG v1(Baseline) vs v2(Metadata+CRAG) Side-by-Side 비교."""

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

    query = "1화 탄지로"
    r1 = v1.query(query)["answer"]
    r2 = v2_agent.invoke({"question": query, "episode_filter": None, "docs": [], "grade": "", "retries": 0, "answer": ""})["answer"]

    visualizer.render_cli_table(f"Ch.09 Side-by-Side ({query})", ["Architecture", "Response"], [["v1 Baseline", r1], ["v2 Metadata+CRAG", r2]])
    body = f"""
    <div class="card"><h3>질의: {html.escape(query)}</h3>
      <table><tr><th>버전</th><th>응답 결과</th></tr>
      <tr><td><b>v1 Baseline</b></td><td>{html.escape(r1)}</td></tr>
      <tr><td><b>v2 Metadata+CRAG</b></td><td class="ok">{html.escape(r2)}</td></tr></table>
    </div>"""
    out = visualizer.save_html_card("ch09_v1_vs_v2.html", "Ch.09 VectorRAG v1 vs v2 비교 패널", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
