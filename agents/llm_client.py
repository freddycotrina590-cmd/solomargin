"""Zero-dependency LLM client supporting deterministic ($0) mode and optional API providers."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any


def load_env_file(root_dir: Path) -> dict[str, str]:
    """Read key=value pairs from .env without overriding already-set OS environment variables."""
    env_path = root_dir / ".env"
    loaded: dict[str, str] = {}
    if not env_path.exists():
        return loaded
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key:
            loaded[key] = value
            os.environ.setdefault(key, value)
    return loaded


class LLMClient:
    """Lightweight LLM adapter using stdlib urllib with safe deterministic fallback."""

    def __init__(self, provider: str | None = None) -> None:
        self.provider = (provider or os.getenv("LLM_PROVIDER") or "deterministic").strip().lower()

    def is_ai_enabled(self) -> bool:
        if self.provider == "gemini":
            return bool(os.getenv("GEMINI_API_KEY"))
        if self.provider == "openai":
            return bool(os.getenv("OPENAI_API_KEY"))
        if self.provider == "openrouter":
            return bool(os.getenv("OPENROUTER_API_KEY"))
        if self.provider == "ollama":
            return True
        return False

    def generate_json(self, prompt: str, fallback: dict[str, Any]) -> dict[str, Any]:
        """Generate structured JSON from configured LLM provider, or return fallback cleanly."""
        if not self.is_ai_enabled() or self.provider == "deterministic":
            return fallback

        try:
            text = self._call_provider(prompt)
            cleaned = self._extract_json_block(text)
            parsed = json.loads(cleaned)
            if isinstance(parsed, dict):
                return parsed
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, json.JSONDecodeError):
            return fallback
        return fallback

    def _call_provider(self, prompt: str) -> str:
        if self.provider == "gemini":
            api_key = os.environ["GEMINI_API_KEY"]
            url = (
                "https://generativelanguage.googleapis.com/v1beta/models/"
                f"gemini-2.0-flash:generateContent?key={api_key}"
            )
            payload = {
                "contents": [{"parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"},
            }
            data = self._post_json(url, payload, headers={})
            return data["candidates"][0]["content"]["parts"][0]["text"]

        if self.provider == "openai":
            url = "https://api.openai.com/v1/chat/completions"
            payload = {
                "model": "gpt-4o-mini",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.4,
            }
            headers = {"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"}
            data = self._post_json(url, payload, headers=headers)
            return data["choices"][0]["message"]["content"]

        if self.provider == "openrouter":
            url = "https://openrouter.ai/api/v1/chat/completions"
            payload = {
                "model": "google/gemini-2.0-flash-exp:free",
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.4,
            }
            headers = {"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"}
            data = self._post_json(url, payload, headers=headers)
            return data["choices"][0]["message"]["content"]

        if self.provider == "ollama":
            url = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434/api/generate")
            payload = {
                "model": os.getenv("OLLAMA_MODEL", "llama3.2"),
                "prompt": prompt,
                "stream": False,
                "format": "json",
            }
            data = self._post_json(url, payload, headers={})
            return data.get("response", "{}")

        raise ValueError(f"Unsupported LLM provider: {self.provider}")

    @staticmethod
    def _post_json(url: str, payload: dict[str, Any], headers: dict[str, str]) -> dict[str, Any]:
        body = json.dumps(payload).encode("utf-8")
        req_headers = {"Content-Type": "application/json", **headers}
        req = urllib.request.Request(url, data=body, headers=req_headers, method="POST")
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))

    @staticmethod
    def _extract_json_block(text: str) -> str:
        stripped = text.strip()
        if stripped.startswith("```"):
            lines = stripped.splitlines()
            if len(lines) >= 3:
                stripped = "\n".join(lines[1:-1]).strip()
        return stripped
