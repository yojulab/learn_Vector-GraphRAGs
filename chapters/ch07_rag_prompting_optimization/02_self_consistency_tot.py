"""Ch.07 - 02: Self-Consistency 다수결 투표 및 Tree-of-Thoughts 패턴."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402  # loads .env.local centrally

from collections import Counter

# 다중 추론 경로 샘플 응답에 대한 Self-Consistency 다수결 집계
candidate_answers = ['물의 호흡', '물의 호흡', '화염의 호흡', '물의 호흡']
winner, votes = Counter(candidate_answers).most_common(1)[0]
print(f'Self-Consistency Winner: {winner} ({votes}/{len(candidate_answers)} votes)')
