"""Ch.08 시각화: LangGraph StateGraph 토폴로지(draw_mermaid) & 상태 전이."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    spec = importlib.util.spec_from_file_location("ch08_loop", Path(__file__).resolve().parent / "02_conditional_routing_loop.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)

    graph = mod.build_routing_graph()
    mermaid = graph.get_graph().draw_mermaid()
    res = graph.invoke({"query": "탄지로의 스승 우로코다키의 또 다른 제자는?", "route": "", "attempts": 0, "max_attempts": 2, "context_found": False, "answer": ""})
    visualizer.render_cli_panel("Ch.08 LangGraph State Snapshot", f"route={res['route']} | attempts={res['attempts']} | answer={res['answer']}")
    out = visualizer.save_mermaid_html("ch08_langgraph_flow.html", "Ch.08 LangGraph 조건부 라우팅 & 순환 루프", mermaid, "LangGraph graph.get_graph().draw_mermaid() 실시간 추출 결과")
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
