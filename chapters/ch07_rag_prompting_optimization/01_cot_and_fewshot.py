"""Ch.07 - 01: Chain-of-Thought(CoT) 및 Few-Shot 프롬프트 템플릿."""

import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import ai_provider  # noqa: E402
import config  # noqa: E402  # loads .env.local centrally

from langchain_core.prompts import PromptTemplate

prompt = PromptTemplate.from_template(
    '문맥을 단계별로 분석(CoT)하여 답변하세요.\n예시: [D1] 제주도는 한라산이 유명하다 -> 핵심: 한라산\n문맥: {context}\n질문: {question}\n단계별 추론:'
)
rendered = prompt.format(context='우로코다키 사콘지는 탄지로를 훈련시킨 스승이다.', question='탄지로의 스승은 누구인가?')
print(rendered)

provider = ai_provider.get_ai_provider()
print(f"[AI Provider: {provider.provider_name} / {provider.model}]")
print(provider.ask(rendered))
