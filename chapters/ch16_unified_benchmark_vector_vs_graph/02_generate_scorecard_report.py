"""Ch.16 - 02: v1~v4 통합 벤치마크 스코어카드 리포트 생성."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

import importlib.util
import pandas as pd

spec = importlib.util.spec_from_file_location('bench', (Path(__file__).resolve().parent / '01_run_v1_to_v4_benchmark.py'))
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)
scorecard = bench.run_benchmark()
df = pd.DataFrame({ver: {'avg_score': v['avg_score'], **v['by_type']} for ver, v in scorecard.items()}).T
print(df)
