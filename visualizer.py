"""Shared Rich CLI & Interactive HTML (Plotly/PyVis/Mermaid) Visualizer for Ch.01 ~ Ch.18."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any, Sequence

import config

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    _CONSOLE = Console()
except ImportError:  # pragma: no cover
    _CONSOLE = None
    Panel = None  # type: ignore[assignment]
    Table = None  # type: ignore[assignment]


def ensure_viz_dir() -> Path:
    """Create datas/viz directory if missing and return its Path."""
    config.VIZ_DIR.mkdir(parents=True, exist_ok=True)
    return config.VIZ_DIR


def render_cli_table(title: str, columns: Sequence[str], rows: Sequence[Sequence[Any]]) -> None:
    """Render a colored Rich table in terminal (or plain text fallback)."""
    if _CONSOLE is not None and Table is not None:
        table = Table(title=title, show_header=True, header_style="bold cyan")
        for col in columns:
            table.add_column(str(col))
        for row in rows:
            table.add_row(*[str(c) for c in row])
        _CONSOLE.print(table)
    else:
        print(f"=== {title} ===")
        print(" | ".join(str(c) for c in columns))
        for row in rows:
            print(" | ".join(str(c) for c in row))


def render_cli_panel(title: str, body: str, style: str = "green") -> None:
    """Render a highlighted Rich panel in terminal."""
    if _CONSOLE is not None and Panel is not None:
        _CONSOLE.print(Panel(body, title=title, border_style=style))
    else:
        print(f"[{title}]\n{body}")


def save_html_card(filename: str, title: str, body_html: str) -> Path:
    """Write a self-contained styled HTML report to datas/viz/<filename>."""
    out_path = ensure_viz_dir() / filename
    doc = f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <title>{html.escape(title)}</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; margin: 28px; background: #0f172a; color: #e2e8f0; }}
    h1 {{ color: #38bdf8; margin-bottom: 12px; }}
    .card {{ background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 18px; margin-bottom: 18px; }}
    table {{ width: 100%; border-collapse: collapse; margin-top: 10px; }}
    th, td {{ border: 1px solid #334155; padding: 8px 12px; text-align: left; }}
    th {{ background: #0f172a; color: #7dd3fc; }}
    .ok {{ color: #4ade80; font-weight: 700; }}
    .warn {{ color: #fbbf24; font-weight: 700; }}
    .bad {{ color: #f87171; font-weight: 700; }}
    .chunk {{ display: inline-block; padding: 4px 8px; margin: 3px; border-radius: 6px; border: 1px solid #475569; }}
    pre {{ background: #020617; padding: 12px; border-radius: 8px; overflow-x: auto; }}
  </style>
</head>
<body>
  <h1>{html.escape(title)}</h1>
  {body_html}
</body>
</html>
"""
    out_path.write_text(doc, encoding="utf-8")
    return out_path


def save_mermaid_html(filename: str, title: str, mermaid_code: str, note: str = "") -> Path:
    """Save an interactive Mermaid diagram HTML page."""
    body = f"""
  <div class="card">
    <p>{html.escape(note)}</p>
    <pre class="mermaid">{html.escape(mermaid_code)}</pre>
  </div>
  <script type="module">
    import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
    mermaid.initialize({{ startOnLoad: true, theme: 'dark' }});
  </script>
"""
    return save_html_card(filename, title, body)


def save_plotly_fig(filename: str, fig: Any) -> Path:
    """Export a Plotly Figure to standalone HTML in datas/viz/."""
    out_path = ensure_viz_dir() / filename
    fig.write_html(str(out_path), include_plotlyjs="cdn")
    return out_path
