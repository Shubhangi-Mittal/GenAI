from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class LLMBackend(Protocol):
    def generate(self, system_prompt: str, user_prompt: str, context: str = "") -> str:
        """Return a grounded text completion from a local model."""


@dataclass
class StubLLM:
    """Safe placeholder until a local model backend is wired in."""

    name: str = "stub-local-llm"

    def generate(self, system_prompt: str, user_prompt: str, context: str = "") -> str:
        preview = context[:400].strip() if context else "No retrieved context provided."
        return (
            f"[{self.name}] System role: {system_prompt[:80]} | "
            f"User request: {user_prompt[:180]} | "
            f"Context preview: {preview}"
        )
