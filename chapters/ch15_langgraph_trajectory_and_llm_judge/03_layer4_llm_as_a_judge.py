"""Ch.15 - 03: Layer 4 Position-Swap Pairwise A/B LLM-as-a-Judge."""

from __future__ import annotations


def judge_pair_deterministic(question: str, ans_a: str, ans_b: str, ground_truth: str) -> str:
    """Deterministic fallback scorer when live LLM API is offline."""
    score_a = sum(1 for tok in ground_truth.split() if tok in ans_a)
    score_b = sum(1 for tok in ground_truth.split() if tok in ans_b)
    if score_a > score_b:
        return "A"
    if score_b > score_a:
        return "B"
    return "TIE"


def pairwise_with_position_swap(question: str, ans_v1: str, ans_v3: str, ground_truth: str) -> dict[str, str]:
    """Run forward (v1=A, v3=B) and swapped (v3=A, v1=B) to eliminate position bias."""
    forward = judge_pair_deterministic(question, ans_v1, ans_v3, ground_truth)
    swapped = judge_pair_deterministic(question, ans_v3, ans_v1, ground_truth)

    if forward == "A" and swapped == "B":
        winner = "v1"
    elif forward == "B" and swapped == "A":
        winner = "v3"
    else:
        winner = "TIE"
    return {"forward": forward, "swapped": swapped, "consistent_winner": winner}


if __name__ == "__main__":
    res = pairwise_with_position_swap(
        "탄지로를 도운 스승의 다른 제자는?",
        "물의 호흡을 사용합니다.",
        "우로코다키의 제자인 사비토와 마코모가 탄지로를 도왔습니다.",
        "사비토 마코모",
    )
    print("Position-Swap Judge Result:", res)
