"""Ch.13 시각화: Hybrid 라우팅 결정 트리 & Self-Healing Cypher Diff."""

from __future__ import annotations

import html
import importlib.util
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    spec = importlib.util.spec_from_file_location("ch13_r", Path(__file__).resolve().parent / "01_router_and_self_healing_cypher.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)

    broken = "MATCH (a)-[:fights]->(b) RETURN a, b"
    healed = mod.self_heal_cypher(broken, "Relationship type")
    samples = [
        ("카마도 탄지로가 사용하는 호흡은?", mod.route_query("카마도 탄지로가 사용하는 호흡은?")),
        ("탄지로의 스승 우로코다키의 또 다른 제자는?", mod.route_query("탄지로의 스승 우로코다키의 또 다른 제자는?")),
        ("나타구모산 에피소드에서 루이와 싸운 인물들의 관계는?", mod.route_query("나타구모산 에피소드에서 루이와 싸운 인물들의 관계는?")),
        ("탄지로의 2026년 서울 방문 일정은?", mod.route_query("탄지로의 2026년 서울 방문 일정은?")),
    ]
    visualizer.render_cli_table("Ch.13 Dynamic Query Routing", ["Query", "Route"], samples)
    visualizer.render_cli_panel("Self-Healing Cypher Diff", f"- Before: {broken}\n+ After : {healed}")

    body = f"""
    <div class="card"><h3>Self-Healing Cypher Diff</h3>
      <p class="bad">- Before: <code>{html.escape(broken)}</code></p>
      <p class="ok">+ After : <code>{html.escape(healed)}</code></p>
    </div>
    <div class="card"><h3>라우팅 결과</h3><table><tr><th>질의</th><th>선택 경로</th></tr>
      {"".join(f"<tr><td>{html.escape(q)}</td><td><b>{r}</b></td></tr>" for q, r in samples)}
    </table></div>"""
    out = visualizer.save_html_card("ch13_hybrid_router.html", "Ch.13 동적 라우터 & Self-Healing Cypher", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
