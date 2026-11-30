"""Ch.07 시각화: 근거 인용([chunk_id]) 연결 하이라이트 & 검증 리포트."""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    chunks = {
        "ep1_01": "카마도 탄지로는 토미오카 기유를 만나 우로코다키 사콘지를 소개받았다.",
        "ep3_02": "탄지로는 사비토와 마코모의 도움으로 큰 바위를 베고 최종 선별에 참가했다.",
    }
    answer = "탄지로는 사비토와 마코모의 도움을 받아 큰 바위를 베었습니다 [ep3_02]. (미검증 예시: [ep99_fake])"

    def _badge(m: re.Match[str]) -> str:
        cid = m.group(1)
        cls = "ok" if cid in chunks else "bad"
        return f'<span class="{cls}">[{html.escape(cid)}]</span>'

    highlighted = re.sub(r"\[([A-Za-z0-9_\-]+)\]", _badge, html.escape(answer))
    src_rows = [[cid, text] for cid, text in chunks.items()]
    visualizer.render_cli_table("Ch.07 Citation Grounding Sources", ["chunk_id", "Source Content"], src_rows)

    body = f'<div class="card"><h3>생성 답변 인용 검증</h3><p>{highlighted}</p></div>'
    body += '<div class="card"><h3>근거 청크 원문</h3><ul>' + "".join(f"<li><b>[{k}]</b> {html.escape(v)}</li>" for k, v in chunks.items()) + "</ul></div>"
    out = visualizer.save_html_card("ch07_citation_grounding.html", "Ch.07 근거 인용([chunk_id]) 연결 하이라이트", body)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
