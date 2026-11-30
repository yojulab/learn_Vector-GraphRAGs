"""Ch.02 - 02: 코사인 유사도, 내적(Dot Product), L2 거리 직접 구현."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import numpy as np

def cosine_sim(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def l2_dist(a, b):
    return float(np.linalg.norm(a - b))

v1 = np.array([0.9, 0.2, 0.1])
v2 = np.array([0.85, 0.25, 0.15])
v3 = np.array([0.1, 0.9, 0.8])
print('cos(v1, v2):', round(cosine_sim(v1, v2), 4))
print('cos(v1, v3):', round(cosine_sim(v1, v3), 4))
print('L2(v1, v2):', round(l2_dist(v1, v2), 4))
