"""Ch.05 시각화: 문맥 압축(Contextual Compression) 전후 길이 · 절감률 및 문서(D1~D8) 상세 비교."""

from __future__ import annotations

import csv
import html
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402
import visualizer  # noqa: E402


def _short_title(text: str, limit: int = 12) -> str:
    t = text.strip()
    return t if len(t) <= limit else t[: limit - 1] + "…"


def main() -> Path:
    with (config.RAW_DATAS_DIR / "documents.csv").open(encoding="utf-8-sig", newline="") as f:
        raw_map = {r["doc_id"]: r for r in csv.DictReader(f)}
    with (config.PROCESSED_DATAS_DIR / "compressed_documents.csv").open(encoding="utf-8-sig", newline="") as f:
        comp_rows = list(csv.DictReader(f))

    records = []
    for cr in comp_rows:
        did = cr.get("doc_id", "")
        if did in raw_map:
            rr = raw_map[did]
            raw_text = rr.get("content", "")
            comp_text = cr.get("content", "")
            raw_len = len(raw_text)
            comp_len = len(comp_text)
            saved_pct = round((1 - comp_len / raw_len) * 100, 1) if raw_len else 0.0
            records.append(
                {
                    "doc_id": did,
                    "title": rr.get("title", did),
                    "short_label": f"{did} · {_short_title(rr.get('title', did))}",
                    "raw_len": raw_len,
                    "comp_len": comp_len,
                    "saved_chars": raw_len - comp_len,
                    "saved_pct": saved_pct,
                    "raw_text": raw_text,
                    "comp_text": comp_text,
                }
            )
        if len(records) >= 8:
            break

    cli_rows = [
        [r["doc_id"], r["title"], r["raw_len"], r["comp_len"], f"{r['saved_pct']}%"]
        for r in records
    ]
    visualizer.render_cli_table(
        "Ch.05 Contextual Compression Before/After",
        ["doc_id", "Title", "Raw Chars", "Compressed", "Saved %"],
        cli_rows,
    )

    total_raw = sum(r["raw_len"] for r in records)
    total_comp = sum(r["comp_len"] for r in records)
    avg_saved = round((1 - total_comp / total_raw) * 100, 1) if total_raw else 0.0
    max_item = max(records, key=lambda r: r["saved_pct"]) if records else None

    chart_payload = json.dumps(
        {
            "labels": [r["short_label"] for r in records],
            "doc_ids": [r["doc_id"] for r in records],
            "titles": [r["title"] for r in records],
            "raw_len": [r["raw_len"] for r in records],
            "comp_len": [r["comp_len"] for r in records],
            "saved_pct": [r["saved_pct"] for r in records],
        },
        ensure_ascii=False,
    )

    table_rows = "".join(
        f"""<tr onclick="inspectDoc('{html.escape(r['doc_id'])}')" style="cursor:pointer">
          <td><span class="badge">{html.escape(r['doc_id'])}</span></td>
          <td><b>{html.escape(r['title'])}</b></td>
          <td>{r['raw_len']}자</td>
          <td class="ok">{r['comp_len']}자</td>
          <td><span class="badge badge-ok">-{r['saved_chars']}자 ({r['saved_pct']}%)</span></td>
          <td style="color:#94a3b8;font-size:12.5px">{html.escape(r['comp_text'][:58])}…</td>
        </tr>"""
        for r in records
    )

    docs_json = json.dumps(records, ensure_ascii=False)
    max_label = f"{max_item['doc_id']} ({max_item['title']})" if max_item else "-"
    max_pct = f"{max_item['saved_pct']}%" if max_item else "0%"

    body = f"""
  <div class="callout">
    <b>💡 <code>D1 ~ D8</code>은 무엇을 의미하나요?</b>
    실습 원천 데이터셋(<code>datas/raw/documents.csv</code>, 총 30건 <code>D1 ~ D30</code>)의 <b>문서 식별자(<code>doc_id</code>)</b>입니다.
    예: <code>D1</code> = 제주도 여행 가이드, <code>D2</code> = 전주/진주 비빔밥 차이점, <code>D5</code> = 이순신 장군의 명량 해전.<br>
    <b>Contextual Compression</b>은 질문과 무관한 배경 서술(노이즈)을 걷어내고 <b>핵심 문장만 남겨 LLM 입력 토큰 비용과 산만함을 줄입니다.</b>
  </div>
  <div class="kpi-grid">
    <div class="kpi"><div class="k-label">비교 대상 문서</div><div class="k-val">D1 ~ D8 (8건)</div><div class="k-sub">datas/raw/documents.csv 기준</div></div>
    <div class="kpi"><div class="k-label">원문 합계 길이</div><div class="k-val">{total_raw:,}자</div><div class="k-sub">압축 전(Raw)</div></div>
    <div class="kpi"><div class="k-label">압축 후 합계 길이</div><div class="k-val ok">{total_comp:,}자</div><div class="k-sub">총 {total_raw - total_comp:,}자 절감 (평균 -{avg_saved}%)</div></div>
    <div class="kpi"><div class="k-label">최대 압축률 문서</div><div class="k-val warn">{max_pct}</div><div class="k-sub">{html.escape(max_label)}</div></div>
  </div>
  <div class="card">
    <h3>1. 문서별 문맥 압축 전(Raw) vs 후(Compressed) 글자 수 비교</h3>
    <div id="comp-chart" style="width:100%;height:420px;"></div>
  </div>
  <div class="card">
    <h3>2. <code>D1 ~ D8</code> 문서 ID 의미 및 원문/압축본 비교 (행을 클릭하면 아래에 원문이 펼쳐집니다)</h3>
    <table>
      <thead><tr><th>문서 ID</th><th>문서 제목 (<code>title</code>)</th><th>원문 길이</th><th>압축 후</th><th>절감률</th><th>압축 결과 미리보기</th></tr></thead>
      <tbody>{table_rows}</tbody>
    </table>
  </div>
  <div class="card">
    <h3>3. 선택 문서 상세 비교 (<span id="sel-doc-title" style="color:#38bdf8">D5 · 이순신 장군의 명량 해전</span>)</h3>
    <div class="grid-2">
      <div>
        <div class="badge" style="margin-bottom:8px">압축 전 원문 (Raw)</div>
        <pre id="sel-raw" style="white-space:pre-wrap;min-height:110px"></pre>
      </div>
      <div>
        <div class="badge badge-ok" style="margin-bottom:8px">압축 후 핵심 (Compressed)</div>
        <pre id="sel-comp" style="white-space:pre-wrap;min-height:110px;border-color:#065f46"></pre>
      </div>
    </div>
  </div>
  <script src="https://cdn.plot.ly/plotly-2.35.2.min.js"></script>
  <script>
    const CHART = {chart_payload};
    const DOCS = {docs_json};

    if (typeof Plotly !== 'undefined') {{
      const hoverRaw = CHART.doc_ids.map((id, i) => `<b>${{id}}: ${{CHART.titles[i]}}</b><br>원문 길이: ${{CHART.raw_len[i]}}자`);
      const hoverComp = CHART.doc_ids.map((id, i) => `<b>${{id}}: ${{CHART.titles[i]}}</b><br>압축 후: ${{CHART.comp_len[i]}}자 (-${{CHART.saved_pct[i]}}%)`);

      Plotly.newPlot('comp-chart', [
        {{
          type: 'bar',
          name: '압축 전 원문 (Raw)',
          x: CHART.labels,
          y: CHART.raw_len,
          text: CHART.raw_len.map(v => v + '자'),
          textposition: 'outside',
          hovertext: hoverRaw,
          hoverinfo: 'text',
          marker: {{ color: '#64748b' }}
        }},
        {{
          type: 'bar',
          name: '압축 후 핵심 (Compressed)',
          x: CHART.labels,
          y: CHART.comp_len,
          text: CHART.comp_len.map((v, i) => `${{v}}자 (-${{CHART.saved_pct[i]}}%)`),
          textposition: 'outside',
          hovertext: hoverComp,
          hoverinfo: 'text',
          marker: {{ color: '#38bdf8' }}
        }}
      ], {{
        barmode: 'group',
        template: 'plotly_dark',
        paper_bgcolor: '#131c31',
        plot_bgcolor: '#0b1120',
        margin: {{ t: 36, r: 24, b: 82, l: 56 }},
        yaxis: {{ title: '문자 수 (Characters)', rangemode: 'tozero' }},
        xaxis: {{ tickangle: -18 }},
        legend: {{ orientation: 'h', y: 1.12, x: 0 }}
      }}, {{ responsive: true }});
    }}

    function inspectDoc(did) {{
      const item = DOCS.find(d => d.doc_id === did) || DOCS[0];
      if (!item) return;
      document.getElementById('sel-doc-title').textContent = `${{item.doc_id}} · ${{item.title}} (-${{item.saved_pct}}%)`;
      document.getElementById('sel-raw').textContent = item.raw_text;
      document.getElementById('sel-comp').textContent = item.comp_text;
    }}
    inspectDoc('D5');
  </script>"""

    out = visualizer.save_html_card(
        "ch05_compression_chart.html",
        "Ch.05 문맥 압축(Contextual Compression) 전후 길이 & D1~D8 문서 비교",
        body,
        subtitle="D1~D8은 datas/raw/documents.csv의 문서 ID이며, 압축 전후 글자 수와 절감률을 함께 비교합니다.",
    )
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
