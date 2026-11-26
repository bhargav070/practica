"""Optional LLM hooks — not required for atom/card pipeline.

No provider credentials are configured in Settings today. Generation uses
curated fact cards + deterministic validation. When OPENAI_API_KEY (or other)
is added, this module can host verify/review passes without silent downgrade.
"""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass
class LlmAvailability:
    available: bool
    provider: str | None
    model: str | None
    detail: str


def check_llm_availability() -> LlmAvailability:
    if os.environ.get("OPENAI_API_KEY", "").strip():
        return LlmAvailability(
            available=True,
            provider="openai",
            model=os.environ.get("OPENAI_MODEL", "gpt-4o"),
            detail="OpenAI key present (not auto-used unless generation mode=llm).",
        )
    if os.environ.get("ANTHROPIC_API_KEY", "").strip():
        return LlmAvailability(
            available=True,
            provider="anthropic",
            model=os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-20250514"),
            detail="Anthropic key present (not auto-used unless generation mode=llm).",
        )
    return LlmAvailability(
        available=False,
        provider=None,
        model=None,
        detail="No LLM API keys in environment; using curated atoms + validators only.",
    )
