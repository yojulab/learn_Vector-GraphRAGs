"""Ch.09 - 01: 동일 예제 통합 데이터(에피소드 JSON) 정제, 한글 요약 매핑 및 청킹 준비."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import config  # noqa: E402

EPISODE_KO_MAP: dict[int, tuple[str, str]] = {
    1: ("1화 잔혹", "숯을 팔고 돌아온 탄지로는 혈귀에게 몰살당한 가족을 발견한다. 유일하게 살아남았지만 혈귀가 된 여동생 네즈코를 지키려다 토미오카 기유를 만나고, 기유의 소개로 사기리산의 우로코다키 사콘지를 찾아간다."),
    2: ("2화 육성자 우로코다키 사콘지", "탄지로와 네즈코는 사기리산으로 향하는 길에 혈귀를 만나 사투를 벌이고, 마침내 스승 우로코다키 사콘지를 만나 귀살대 입대를 위한 혹독한 훈련을 시작한다."),
    3: ("3화 사비토와 마코모", "최종 선별에 도전하기 전 거대한 바위를 베어야 하는 과제 앞에서 탄지로는 사비토와 마코모의 도움을 받아 물의 호흡을 체득하고 바위를 양단하는 데 성공한다."),
    4: ("4화 최종 선별", "후지카사네산에서 열린 7일간의 최종 선별에서 탄지로는 우로코다키의 제자들을 노리던 손 혈귀를 물리치고 생존해 귀살대원이 된다."),
    5: ("5화 저마다의 강철", "최종 선별을 통과한 탄지로는 일륜도 광석을 고르고 우로코다키의 집으로 돌아가 각성한 네즈코와 눈물의 재회를 나눈다."),
    11: ("11화 츠즈미 저택", "탄지로·젠이츠·이노스케가 츠즈미 저택에 진입해 혈귀 쿄우가이의 공간 조작 혈귀술과 맞선다."),
    12: ("12화 멧돼지는 이빨을 드러내고 젠이츠는 잠든다", "탄지로는 쿄우가이의 약점을 간파하고 젠이츠는 수면 상태에서 벽력일섬을 발동해 혈귀를 처치한다."),
    19: ("19화 히노카미", "나타구모산에서 십이귀월 하현 5 루이와의 사투 중 탄지로는 히노카미 카구라 원무를 각성해 네즈코의 폭혈과 함께 반격한다."),
    20: ("20화 모조 가족", "토미오카 기유가 물의 호흡 11형 잔잔한 물결로 루이를 베고, 코쵸우 시노부가 나타구모산 임무를 마무리한다."),
}


def load_unified_episodes() -> list[dict]:
    """Load unified raw episode JSON from datas/raw/."""
    for fname in ("raw_data_v3.json", "raw_data.json"):
        path = config.RAW_DATAS_DIR / fname
        if path.exists():
            with path.open("r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                return data.get("episodes", [data])
    return []


def chunk_episodes(episodes: list[dict], chunk_size: int = 400, overlap: int = 50) -> list[dict]:
    """Split episode summaries into overlapping chunks with Korean/English metadata."""
    chunks: list[dict] = []
    for idx, ep in enumerate(episodes, start=1):
        ep_num = int(ep.get("episode_num") or ep.get("episode_overall") or idx)
        title_en = ep.get("title", f"Episode {idx}")
        ko_title, ko_summary = EPISODE_KO_MAP.get(
            ep_num,
            (f"{ep_num}화 {title_en}", f"{ep_num}화({title_en}) 에피소드 줄거리입니다."),
        )
        raw_text = (
            ep.get("synopsis")
            or ep.get("summary")
            or ep.get("content")
            or ep.get("text")
            or json.dumps(ep, ensure_ascii=False)
        )
        start = 0
        part = 0
        while start < len(raw_text):
            end = start + chunk_size
            chunks.append(
                {
                    "chunk_id": f"ep{ep_num}_p{part}",
                    "episode_num": ep_num,
                    "title": title_en,
                    "title_ko": ko_title,
                    "summary_ko": ko_summary,
                    "text": raw_text[start:end],
                    "metadata": {"episode_num": ep_num, "title": title_en, "title_ko": ko_title},
                }
            )
            if end >= len(raw_text):
                break
            start = max(0, end - overlap)
            part += 1
    return chunks


if __name__ == "__main__":
    episodes = load_unified_episodes()
    chunks = chunk_episodes(episodes)
    print(f"로드된 에피소드: {len(episodes)}화, 생성된 청크: {len(chunks)}개")
