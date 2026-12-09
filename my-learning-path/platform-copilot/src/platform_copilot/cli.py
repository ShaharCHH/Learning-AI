"""Week 1 CLI: python -m platform_copilot.cli "your prompt" [--temperature 0.2]

Week 1 exercise: add --stream (stream=True, print deltas as they arrive, then log usage).
"""

from __future__ import annotations

import argparse

from .config import Settings
from .llm import LLMClient

SYSTEM = "You are a concise assistant for an OpenShift platform team."


def main() -> None:
    p = argparse.ArgumentParser(description="Ask the configured LLM backend")
    p.add_argument("prompt")
    p.add_argument("--temperature", type=float, default=0.2)
    p.add_argument("--max-tokens", type=int, default=512)
    args = p.parse_args()

    settings = Settings.from_env()
    llm = LLMClient(settings)
    r = llm.chat(
        [{"role": "system", "content": SYSTEM}, {"role": "user", "content": args.prompt}],
        temperature=args.temperature,
        max_tokens=args.max_tokens,
    )
    print(r.text)
    print(
        f"\n[{r.model} @ {settings.base_url}] in={r.input_tokens} out={r.output_tokens} "
        f"latency={r.latency_s}s cost=${r.cost_usd:.6f} finish={r.finish_reason}"
    )


if __name__ == "__main__":
    main()
