"""Pluggable LLM backend interface.

Each backend implements a common ``generate_reply`` method so the workflow
pipeline can switch between providers without changing its own logic.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass
class ReplyResult:
    """Structured result returned by a backend."""

    text: str
    model: str
    backend: str


class LLMBackend(Protocol):
    """Protocol every LLM backend must implement."""

    name: str

    def generate_reply(self, message: str, system_prompt: str,
                       max_tokens: int) -> ReplyResult:
        """Generate a reply for the incoming message."""
        ...


class EchoBackend:
    """Fallback backend that echoes back the message.

    Used when no external provider is configured, so the pipeline can still
    be tested offline.
    """

    name = "echo"

    def generate_reply(self, message: str, system_prompt: str,
                       max_tokens: int) -> ReplyResult:
        return ReplyResult(
            text=f"(echo) {message}",
            model="echo",
            backend=self.name,
        )
