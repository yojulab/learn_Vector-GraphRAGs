"""Ch.02 - 03: PCA 기반 2D/3D 의미 공간 시각화."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import numpy as np
from sklearn.decomposition import PCA

labels = ['탄지로', '네즈코', '기유', '우로코다키', '무잔', '루이']
vecs = np.array([
    [0.9, 0.8, 0.1, 0.0],
    [0.85, 0.75, 0.2, 0.1],
    [0.8, 0.9, 0.05, 0.0],
    [0.75, 0.85, 0.1, 0.05],
    [0.1, 0.0, 0.95, 0.9],
    [0.2, 0.1, 0.85, 0.8],
])
pca = PCA(n_components=2)
coords = pca.fit_transform(vecs)
for lbl, (x, y) in zip(labels, coords):
    print(f'{lbl}: ({x:.3f}, {y:.3f})')
