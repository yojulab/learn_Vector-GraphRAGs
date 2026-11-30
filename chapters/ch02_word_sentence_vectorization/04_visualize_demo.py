"""Ch.02 시각화: 3D 의미 벡터 공간(인간 vs 도깨비 군집) Plotly 인터랙티브 산점도."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
from sklearn.decomposition import PCA

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import visualizer  # noqa: E402


def main() -> Path:
    entities = [
        ("카마도 탄지로", "인간", [0.92, 0.85, 0.12, 0.05]),
        ("카마도 네즈코", "인간/혈귀", [0.84, 0.78, 0.25, 0.18]),
        ("토미오카 기유", "인간", [0.88, 0.90, 0.08, 0.04]),
        ("우로코다키 사콘지", "인간", [0.80, 0.88, 0.10, 0.06]),
        ("사비토", "인간", [0.83, 0.81, 0.12, 0.09]),
        ("키부츠지 무잔", "도깨비", [0.10, 0.05, 0.96, 0.92]),
        ("루이", "도깨비", [0.18, 0.12, 0.88, 0.84]),
        ("쿄우가이", "도깨비", [0.22, 0.15, 0.82, 0.79]),
    ]
    vecs = np.array([e[2] for e in entities])
    coords = PCA(n_components=3).fit_transform(vecs)

    rows = [[e[0], e[1], f"({c[0]:.3f}, {c[1]:.3f}, {c[2]:.3f})"] for e, c in zip(entities, coords)]
    visualizer.render_cli_table("Ch.02 3D PCA Vector Coordinates", ["Entity", "Group", "PCA (x, y, z)"], rows)

    fig = go.Figure()
    for grp, color in [("인간", "#38bdf8"), ("인간/혈귀", "#a78bfa"), ("도깨비", "#f87171")]:
        idx = [i for i, e in enumerate(entities) if e[1] == grp]
        fig.add_trace(go.Scatter3d(
            x=coords[idx, 0], y=coords[idx, 1], z=coords[idx, 2],
            mode="markers+text", name=grp,
            text=[entities[i][0] for i in idx], textposition="top center",
            marker=dict(size=9, color=color),
        ))
    fig.update_layout(title="Ch.02 3D 의미 벡터 공간 (인간 vs 도깨비 군집)", template="plotly_dark")
    out = visualizer.save_plotly_fig("ch02_3d_vector_space.html", fig)
    visualizer.render_cli_panel("HTML Saved", str(out))
    return out


if __name__ == "__main__":
    main()
