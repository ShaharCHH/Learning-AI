"""Settings from environment (.env). One place to switch backends."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_key: str
    model: str
    price_in_per_mtok: float = 0.0   # USD per 1M input tokens
    price_out_per_mtok: float = 0.0  # USD per 1M output tokens
    timeout_s: float = 60.0
    log_path: str = "logs/calls.jsonl"

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        missing = [k for k in ("LLM_BASE_URL", "LLM_MODEL") if not os.getenv(k)]
        if missing:
            raise RuntimeError(f"Missing env vars: {', '.join(missing)} (copy .env.example to .env)")
        return cls(
            base_url=os.environ["LLM_BASE_URL"],
            api_key=os.getenv("LLM_API_KEY", "none"),
            model=os.environ["LLM_MODEL"],
            price_in_per_mtok=float(os.getenv("LLM_PRICE_IN_PER_MTOK", "0")),
            price_out_per_mtok=float(os.getenv("LLM_PRICE_OUT_PER_MTOK", "0")),
            timeout_s=float(os.getenv("LLM_TIMEOUT_S", "60")),
            log_path=os.getenv("LLM_LOG_PATH", "logs/calls.jsonl"),
        )
