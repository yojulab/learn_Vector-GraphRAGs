"""Ch.18 시각화: FastAPI · MCP 서빙 현황 & 온라인 피드백 환류 대시보드."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def main() -> Path:
    fb_file = config.EVAL_DATAS_DIR / "feedback_candidates.jsonl"
    fb_count = len([ln for ln in fb_file.read_text(encoding="utf-8").splitlines() if ln.strip()]) if fb_file.exists() else 0
    rows = [
        ["FastAPI Server", "01_fastapi_agent_server.py", "Track A(Neo4j) / Track B(AGE) REST API"],
        ["MCP GraphDB Server", "02_mcp_graphdb_server.py", "Read-Only Cypher & DB Inspector Stdio Tools"],
        ["Feedback Loop", f"feedback_candidates.jsonl ({fb_count}건)", "사용자 오답 교정 → Golden Dataset 환류"],
    ]
    visualizer.render_cli_table("Ch.18 Production Serving & Feedback Loop", ["Component", "Module / Artifact", "Role"], rows)
    body = '<div class="card"><table><tr><th>컴포넌트</th><th>모듈 / 파일</th><th>역할</th></tr>' + "".join(
        f"<tr><td><b>{html.escape(r[0])}</b></td><td><code>{html.escape(r[1])}</code></td><td>{html.escape(r[2])}</td></tr>" for r in rows
    ) + "</table></div>"
    out = visualizer.save_html_card("ch18_serving_dashboard.html", "Ch.18 FastAPI · MCP 서빙 & 피드백 환류 대시보드", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
