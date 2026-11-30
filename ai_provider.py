"""Polymorphic AI Provider Interface (BaseAIProvider) for Any-AI execution.

사용자는 `.env.local`의 `AI_PROVIDER`, `AI_API_KEY`, `AI_BASE_URL`, `LLM_MODEL`,
`EMBEDDING_PROVIDER`, `EMBEDDING_MODEL`만 설정하면 OpenAI, Ollama, Anthropic(Claude),
Google Gemini 및 기타 OpenAI 호환 API를 동일한 인터페이스로 교체해 실행할 수 있습니다.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, TypeVar

import requests

import config

T = TypeVar("T")


def deterministic_embed(text: str, dim: int = config.EMBEDDING_DIMENSION) -> list[float]:
    """Generate a deterministic unit-normalized hash vector when live embedding APIs are offline."""
    vec = [0.0] * dim
    tokens = text.lower().split() or [text.lower()]
    for tok in tokens:
        digest = hashlib.sha256(tok.encode("utf-8")).digest()
        for idx in range(0, len(digest), 2):
            pos = int.from_bytes(digest[idx : idx + 2], "big") % dim
            vec[pos] += 1.0
    norm = math.sqrt(sum(v * v for v in vec)) or 1.0
    return [v / norm for v in vec]


def _normalize_dim(vec: list[float], target_dim: int) -> list[float]:
    if len(vec) == target_dim:
        return vec
    if len(vec) > target_dim:
        return vec[:target_dim]
    return vec + [0.0] * (target_dim - len(vec))


class BaseAIProvider(ABC):
    """Abstract base interface that every AI company/runtime provider must implement."""

    provider_name: str = "base"

    def __init__(
        self,
        model: str,
        api_key: str = "",
        base_url: str = "",
        embedding_model: str = "",
        embedding_dim: int = config.EMBEDDING_DIMENSION,
        fallback_offline: bool = config.AI_FALLBACK_OFFLINE,
    ) -> None:
        self.model = model
        self.api_key = api_key
        self.base_url = base_url
        self.embedding_model = embedding_model or config.EMBEDDING_MODEL
        self.embedding_dim = embedding_dim
        self.fallback_offline = fallback_offline

    @abstractmethod
    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0, **kwargs: Any) -> str:
        """Send chat messages and return assistant text content."""

    @abstractmethod
    def embed(self, texts: list[str]) -> list[list[float]]:
        """Generate embedding vectors for a batch of texts."""

    def embed_query(self, text: str) -> list[float]:
        """Generate a single embedding vector for a query string."""
        return self.embed([text])[0]

    def ask(self, prompt: str, system: str | None = None, temperature: float = 0.0) -> str:
        """Convenience wrapper for single-turn prompts."""
        messages: list[dict[str, str]] = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        return self.chat(messages, temperature=temperature)

    def chat_structured(self, prompt: str, response_model: type[T], temperature: float = 0.0) -> T:
        """Request JSON matching a Pydantic model and validate the parsed output."""
        schema_hint = ""
        if hasattr(response_model, "model_json_schema"):
            schema_hint = json.dumps(response_model.model_json_schema(), ensure_ascii=False)
        raw = self.ask(
            f"{prompt}\n\n반드시 아래 JSON 스키마만 유효한 JSON 객체로 반환하세요:\n{schema_hint}",
            temperature=temperature,
        )
        cleaned = raw.strip()
        if "```" in cleaned:
            cleaned = cleaned.split("```")[1]
            if cleaned.startswith("json"):
                cleaned = cleaned[4:]
            cleaned = cleaned.strip()
        if hasattr(response_model, "model_validate_json"):
            return response_model.model_validate_json(cleaned)  # type: ignore[attr-defined]
        return response_model(**json.loads(cleaned))

    def as_openai_client(self) -> "_ProviderOpenAIAdapter":
        """Expose an OpenAI-SDK-compatible `.chat.completions.create` / `.embeddings.create` adapter."""
        return _ProviderOpenAIAdapter(self)


class OpenAICompatibleProvider(BaseAIProvider):
    """Provider for OpenAI, Ollama (/v1), vLLM, Groq, OpenRouter, and compatible APIs."""

    provider_name = "openai_compatible"

    def __init__(self, *args: Any, provider_label: str = "openai_compatible", **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.provider_name = provider_label
        if not self.base_url:
            self.base_url = (
                "http://localhost:11434/v1"
                if provider_label == "ollama"
                else "https://api.openai.com/v1"
            )

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0, **kwargs: Any) -> str:
        url = f"{self.base_url.rstrip('/')}/chat/completions"
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            **kwargs,
        }
        try:
            resp = requests.post(url, headers=self._headers(), json=payload, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        except Exception as exc:
            if self.fallback_offline:
                return f"[OfflineFallback:{self.provider_name}:{self.model}] {messages[-1].get('content', '')[:120]} ({exc})"
            raise

    def embed(self, texts: list[str]) -> list[list[float]]:
        url = f"{self.base_url.rstrip('/')}/embeddings"
        payload = {"model": self.embedding_model, "input": texts}
        try:
            resp = requests.post(url, headers=self._headers(), json=payload, timeout=60)
            resp.raise_for_status()
            items = resp.json()["data"]
            return [_normalize_dim(item["embedding"], self.embedding_dim) for item in items]
        except Exception:
            if self.fallback_offline:
                return [deterministic_embed(t, self.embedding_dim) for t in texts]
            raise


class AnthropicProvider(BaseAIProvider):
    """Provider for Anthropic Claude Messages API."""

    provider_name = "anthropic"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        if not self.base_url or "11434" in self.base_url:
            self.base_url = "https://api.anthropic.com/v1"

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0, **kwargs: Any) -> str:
        system_parts = [m["content"] for m in messages if m.get("role") == "system"]
        user_msgs = [m for m in messages if m.get("role") != "system"]
        url = f"{self.base_url.rstrip('/')}/messages"
        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
        }
        payload: dict[str, Any] = {
            "model": self.model,
            "max_tokens": kwargs.get("max_tokens", 1024),
            "temperature": temperature,
            "messages": user_msgs,
        }
        if system_parts:
            payload["system"] = "\n".join(system_parts)
        try:
            resp = requests.post(url, headers=headers, json=payload, timeout=60)
            resp.raise_for_status()
            blocks = resp.json().get("content", [])
            return "".join(b.get("text", "") for b in blocks if b.get("type") == "text")
        except Exception as exc:
            if self.fallback_offline:
                return f"[OfflineFallback:anthropic:{self.model}] {user_msgs[-1].get('content', '')[:120]} ({exc})"
            raise

    def embed(self, texts: list[str]) -> list[list[float]]:
        # Anthropic does not expose native embeddings; use deterministic fallback unless delegated
        return [deterministic_embed(t, self.embedding_dim) for t in texts]


class GeminiProvider(BaseAIProvider):
    """Provider for Google Gemini REST API (generateContent & embedContent)."""

    provider_name = "gemini"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        if not self.base_url or "11434" in self.base_url:
            self.base_url = "https://generativelanguage.googleapis.com/v1beta"

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0, **kwargs: Any) -> str:
        url = f"{self.base_url.rstrip('/')}/models/{self.model}:generateContent?key={self.api_key}"
        contents = [
            {
                "role": "model" if m.get("role") == "assistant" else "user",
                "parts": [{"text": m.get("content", "")}],
            }
            for m in messages
        ]
        payload = {"contents": contents, "generationConfig": {"temperature": temperature}}
        try:
            resp = requests.post(url, json=payload, timeout=60)
            resp.raise_for_status()
            cands = resp.json().get("candidates", [])
            parts = cands[0]["content"]["parts"] if cands else []
            return "".join(p.get("text", "") for p in parts)
        except Exception as exc:
            if self.fallback_offline:
                return f"[OfflineFallback:gemini:{self.model}] {messages[-1].get('content', '')[:120]} ({exc})"
            raise

    def embed(self, texts: list[str]) -> list[list[float]]:
        url = f"{self.base_url.rstrip('/')}/models/{self.embedding_model}:embedContent?key={self.api_key}"
        vectors: list[list[float]] = []
        try:
            for t in texts:
                resp = requests.post(
                    url,
                    json={"content": {"parts": [{"text": t}]}},
                    timeout=30,
                )
                resp.raise_for_status()
                values = resp.json()["embedding"]["values"]
                vectors.append(_normalize_dim(values, self.embedding_dim))
            return vectors
        except Exception:
            if self.fallback_offline:
                return [deterministic_embed(t, self.embedding_dim) for t in texts]
            raise


class OfflineFallbackProvider(BaseAIProvider):
    """Deterministic local provider for zero-network classroom demos and CI."""

    provider_name = "offline"

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.0, **kwargs: Any) -> str:
        last = messages[-1].get("content", "") if messages else ""
        return f"[OfflineProvider:{self.model}] {last[:180]}"

    def embed(self, texts: list[str]) -> list[list[float]]:
        return [deterministic_embed(t, self.embedding_dim) for t in texts]


@dataclass
class _AdapterMsg:
    content: str


@dataclass
class _AdapterChoice:
    message: _AdapterMsg


@dataclass
class _AdapterChatResp:
    choices: list[_AdapterChoice]


@dataclass
class _AdapterEmbedItem:
    embedding: list[float]


@dataclass
class _AdapterEmbedResp:
    data: list[_AdapterEmbedItem]


class _ProviderOpenAIAdapter:
    """Thin adapter exposing `.chat.completions.create` and `.embeddings.create` on BaseAIProvider."""

    def __init__(self, provider: BaseAIProvider) -> None:
        self._provider = provider
        self.chat = self._ChatNamespace(provider)
        self.embeddings = self._EmbeddingsNamespace(provider)

    class _ChatNamespace:
        def __init__(self, provider: BaseAIProvider) -> None:
            self.completions = self._Completions(provider)

        class _Completions:
            def __init__(self, provider: BaseAIProvider) -> None:
                self._provider = provider

            def create(self, model: str | None = None, messages: list[dict[str, str]] | None = None, temperature: float = 0.0, **kwargs: Any) -> _AdapterChatResp:
                text = self._provider.chat(messages or [], temperature=temperature, **kwargs)
                return _AdapterChatResp(choices=[_AdapterChoice(message=_AdapterMsg(content=text))])

    class _EmbeddingsNamespace:
        def __init__(self, provider: BaseAIProvider) -> None:
            self._provider = provider

        def create(self, model: str | None = None, input: list[str] | str = "") -> _AdapterEmbedResp:
            texts = [input] if isinstance(input, str) else list(input)
            vecs = self._provider.embed(texts)
            return _AdapterEmbedResp(data=[_AdapterEmbedItem(embedding=v) for v in vecs])


PROVIDER_REGISTRY: dict[str, type[BaseAIProvider]] = {
    "ollama": OpenAICompatibleProvider,
    "openai": OpenAICompatibleProvider,
    "openai_compatible": OpenAICompatibleProvider,
    "anthropic": AnthropicProvider,
    "gemini": GeminiProvider,
    "offline": OfflineFallbackProvider,
}


def get_ai_provider(
    provider: str | None = None,
    model: str | None = None,
    api_key: str | None = None,
    base_url: str | None = None,
    embedding_model: str | None = None,
) -> BaseAIProvider:
    """Instantiate a BaseAIProvider subclass from arguments or `.env.local` settings."""
    name = (provider or os.getenv("AI_PROVIDER") or config.AI_PROVIDER).strip().lower()
    cls = PROVIDER_REGISTRY.get(name, OpenAICompatibleProvider)

    resolved_model = model or os.getenv("LLM_MODEL") or config.LLM_MODEL
    resolved_emb_model = embedding_model or os.getenv("EMBEDDING_MODEL") or config.EMBEDDING_MODEL
    resolved_key = api_key or os.getenv("AI_API_KEY") or config.AI_API_KEY
    resolved_url = base_url or os.getenv("AI_BASE_URL") or config.AI_BASE_URL

    if cls is OpenAICompatibleProvider:
        if name == "openai" and (not base_url) and "11434" in resolved_url:
            resolved_url = "https://api.openai.com/v1"
        return OpenAICompatibleProvider(
            model=resolved_model,
            api_key=resolved_key,
            base_url=resolved_url,
            embedding_model=resolved_emb_model,
            provider_label=name,
        )
    return cls(
        model=resolved_model,
        api_key=resolved_key,
        base_url=resolved_url,
        embedding_model=resolved_emb_model,
    )


def get_embedding_provider(
    provider: str | None = None,
    embedding_model: str | None = None,
    api_key: str | None = None,
    base_url: str | None = None,
) -> BaseAIProvider:
    """Instantiate a BaseAIProvider configured specifically for embeddings."""
    return get_ai_provider(
        provider=provider or os.getenv("EMBEDDING_PROVIDER") or config.EMBEDDING_PROVIDER,
        api_key=api_key or os.getenv("EMBEDDING_API_KEY") or config.EMBEDDING_API_KEY,
        base_url=base_url or os.getenv("EMBEDDING_BASE_URL") or config.EMBEDDING_BASE_URL,
        embedding_model=embedding_model or os.getenv("EMBEDDING_MODEL") or config.EMBEDDING_MODEL,
    )
