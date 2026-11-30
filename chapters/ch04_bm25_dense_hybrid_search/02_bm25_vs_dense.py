"""Ch.04 - 02: BM25(키워드) vs Dense(의미) 검색 특성 비교."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

# 고유명사/정확 키워드는 BM25가 강하고, 동의어/의미 확장은 Dense가 강합니다.
print('BM25 vs Dense 비교 실험 준비 완료')
