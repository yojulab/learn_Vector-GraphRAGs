"""Ch.02 - 01: One-Hot에서 Word2Vec, Sentence Embedding까지의 진화."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import numpy as np

vocab = ['탄지로', '네즈코', '물의호흡', '도깨비']
one_hot = np.eye(len(vocab))
print('One-Hot Matrix:\n', one_hot)
print('내적 (탄지로 vs 네즈코):', np.dot(one_hot[0], one_hot[1]))

# Sentence Embedding (Mean Pooling 개념 시뮬레이션)
token_embs = np.array([[0.8, 0.2, 0.1], [0.7, 0.3, 0.2]])
sentence_emb = token_embs.mean(axis=0)
print('Sentence Embedding:', sentence_emb)
