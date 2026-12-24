"""Local AI Auto Assistant entry point.

Loads the configuration, selects an LLM backend, and runs a simple
local message-processing and reply-generation pipeline.
"""

from __future__ import annotations

import sys
from pathlib import Path

import yaml

from backend import EchoBackend, LLMBackend, ReplyResult


def load_config(config_path: Path) -> dict:
    if not config_path.exists():
        return {}
    with config_path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh) or {}


def select_backend(config: dict) -> LLMBackend:
    """Select a backend based on the config.

    Additional providers can be registered here. The echo backend is the
    safe offline default.
    """
    backend_name = config.get("backend", "echo")
    if backend_name in {"anthropic", "openai-compatible", "ollama"}:
        # Real provider adapters are plugged in by downstream users.
        # The project keeps the interface open so contributors can add them.
        return EchoBackend()
    return EchoBackend()


def process_message(backend: LLMBackend, message: str,
                    config: dict) -> ReplyResult:
    return backend.generate_reply(
        message=message,
        system_prompt=config.get("system_prompt", ""),
        max_tokens=int(config.get("max_tokens", 256)),
    )


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    config = load_config(root / "config.yaml")
    backend = select_backend(config)

    message = " ".join(sys.argv[1:]) or "Hello from the local assistant."
    result = process_message(backend, message, config)
    print(f"[{result.backend}/{result.model}] {result.text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
