"""Backend-agnostic chat client.

Every OpenAI-compatible server (Ollama, llama.cpp, vLLM, OpenShift AI, most providers)
accepts the same /v1/chat/completions request, so one client covers all of them.
Each call is logged to JSONL with tokens, latency and cost — that log is your Phase 1
measurement source.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from openai import OpenAI

from .config import Settings

Message = dict[str, Any]


@dataclass
class ChatResult:
    text: str
    model: str
    input_tokens: int
    output_tokens: int
    latency_s: float
    cost_usd: float
    finish_reason: str | None


class LLMClient:
    def __init__(self, settings: Settings, client: Any | None = None) -> None:
        self.settings = settings
        # `client` is injectable so tests can run without a server.
        self._client = client or OpenAI(
            base_url=settings.base_url,
            api_key=settings.api_key,
            timeout=settings.timeout_s,
            max_retries=2,
        )

    def cost(self, input_tokens: int, output_tokens: int) -> float:
        s = self.settings
        return (input_tokens * s.price_in_per_mtok + output_tokens * s.price_out_per_mtok) / 1_000_000

    def chat(self, messages: list[Message], **params: Any) -> ChatResult:
        """Send one chat completion. Extra params (temperature, max_tokens, tools...) pass through."""
        start = time.perf_counter()
        resp = self._client.chat.completions.create(
            model=self.settings.model, messages=messages, **params
        )
        latency = time.perf_counter() - start

        usage = resp.usage
        in_tok = usage.prompt_tokens if usage else 0
        out_tok = usage.completion_tokens if usage else 0
        choice = resp.choices[0]

        result = ChatResult(
            text=choice.message.content or "",
            model=resp.model or self.settings.model,
            input_tokens=in_tok,
            output_tokens=out_tok,
            latency_s=round(latency, 3),
            cost_usd=round(self.cost(in_tok, out_tok), 8),
            finish_reason=choice.finish_reason,
        )
        self._log(messages, params, result)
        return result

    def _log(self, messages: list[Message], params: dict[str, Any], result: ChatResult) -> None:
        path = Path(self.settings.log_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        record = {
            "ts": datetime.now(timezone.utc).isoformat(),
            "base_url": self.settings.base_url,
            "params": {k: v for k, v in params.items() if k != "tools"},
            "n_messages": len(messages),
            **asdict(result),
        }
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
