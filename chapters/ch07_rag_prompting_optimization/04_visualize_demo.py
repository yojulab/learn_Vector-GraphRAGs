"""Ch.07 시각화: 근거 인용([chunk_id]) 인터랙티브 연결 하이라이트 & 환각 탐지 리포트."""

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
    answer = "탄지로는 사비토와 마코모의 도움을 받아 큰 바위를 베었습니다 [ep3_02]. (미검증 환각 인용 예시: [ep99_fake])"

    found_ids = re.findall(r"\[([A-Za-z0-9_\-]+)\]", answer)
    valid_cnt = sum(1 for cid in found_ids if cid in chunks)
    invalid_cnt = len(found_ids) - valid_cnt
    rate = (valid_cnt / len(found_ids) * 100.0) if found_ids else 0.0

    def _badge(m: re.Match[str]) -> str:
        cid = m.group(1)
        is_ok = cid in chunks
        cls = "badge badge-ok" if is_ok else "badge badge-bad"
        status = "검증됨" if is_ok else "환각 의심!"
        return (
            f'<button type="button" class="{cls}" style="cursor:pointer" '
            f'onclick="inspectCite(\'{html.escape(cid)}\', {str(is_ok).lower()})">'
            f'[{html.escape(cid)}] · {status}</button>'
        )

    highlighted = re.sub(r"\[([A-Za-z0-9_\-]+)\]", _badge, html.escape(answer))
    src_rows = [[cid, text] for cid, text in chunks.items()]
    visualizer.render_cli_table("Ch.07 Citation Grounding Sources", ["chunk_id", "Source Content"], src_rows)

    chunk_cards = "".join(
        f'<div id="chunk-{html.escape(k)}" class="card" style="margin-bottom:10px;transition:border-color .2s">'
        f'<span class="badge">[{html.escape(k)}]</span> '
        f'<span style="margin-left:8px">{html.escape(v)}</span></div>'
        for k, v in chunks.items()
    )

    body = f"""
  <div class="callout">
    <b>💡 근거 고정(Citation Grounding) 원리:</b> LLM에게 모든 주장 뒤에 <code>[chunk_id]</code>를 강제 부착하게 한 뒤,
    정규식(<code>r"\\[([A-Za-z0-9_\\-]+)\\]"</code>)으로 실제 검색된 청크 ID 집합에 존재하는지 자동 검증합니다.
    아래 인용 배지를 <b>클릭</b>해 원문 매칭 여부를 직접 확인해 보세요.
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div class="k-label">추출된 인용 수</div><div class="k-val">{len(found_ids)}건</div><div class="k-sub">정규식 자동 파싱</div></div>
    <div class="kpi"><div class="k-label">유효 근거 인용</div><div class="k-val ok">{valid_cnt}건</div><div class="k-sub">검색 청크와 일치</div></div>
    <div class="kpi"><div class="k-label">환각(미존재) 인용</div><div class="k-val bad">{invalid_cnt}건</div><div class="k-sub">즉시 차단/경고 대상</div></div>
    <div class="kpi"><div class="k-label">Citation Grounding Rate</div><div class="k-val warn">{rate:.0f}%</div><div class="k-sub">목표 임계치: 100%</div></div>
  </div>
  <div class="card">
    <h3>1. LLM 생성 답변 (인용 배지를 클릭해 보세요)</h3>
    <p style="font-size:16px;line-height:1.9">{highlighted}</p>
    <div id="inspect-msg" style="margin-top:10px;padding:10px 14px;border-radius:8px;background:#0f172a;border:1px solid #334155;font-size:13.5px;color:#94a3b8">
      👆 위 <code>[ep3_02]</code> 또는 <code>[ep99_fake]</code> 배지를 클릭하면 근거 청크 연결 상태가 표시됩니다.
    </div>
  </div>
  <div class="card">
    <h3>2. 검색된 근거 청크 원문 (Retrieved Context Pool)</h3>
    {chunk_cards}
  </div>
  <script>
    function inspectCite(cid, isValid) {{
      document.querySelectorAll('[id^="chunk-"]').forEach(el => {{
        el.style.borderColor = '#26344f';
        el.style.background = '#131c31';
      }});
      const msg = document.getElementById('inspect-msg');
      if (isValid) {{
        const target = document.getElementById('chunk-' + cid);
        if (target) {{
          target.style.borderColor = '#4ade80';
          target.style.background = 'rgba(74, 222, 128, 0.12)';
        }}
        msg.innerHTML = '<span class="ok">✓ 검증 통과:</span> <code>[' + cid + ']</code>는 실제 검색된 청크 풀에 존재합니다. 아래 초록색으로 강조된 원문을 확인하세요.';
      }} else {{
        msg.innerHTML = '<span class="bad">✗ 환각 탐지:</span> <code>[' + cid + ']</code>는 검색 컨텍스트에 없는 가짜 출처입니다. 프로덕션에서는 재생성 또는 답변 거부(Abstain)를 트리거합니다.';
      }}
    }}
  </script>"""
    out = visualizer.save_html_card(
        "ch07_citation_grounding.html",
        "Ch.07 근거 인용([chunk_id]) 인터랙티브 검증 리포트",
        body,
        subtitle="정규식 기반 인용 무결성 검사로 LLM의 가짜 출처(환각)를 자동 탐지합니다.",
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
