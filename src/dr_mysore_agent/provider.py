from __future__ import annotations

import json
import os
from dataclasses import dataclass
from urllib import request


class ProviderError(RuntimeError):
    pass


@dataclass
class ProviderResponse:
    provider: str
    model: str
    text: str


def run_dry(prompt: str, system_prompt: str, model: str) -> ProviderResponse:
    text = (
        "dry-run provider\n\n"
        f"model: {model}\n\n"
        "system prompt preview:\n"
        f"{system_prompt[:1000]}\n\n"
        "user prompt:\n"
        f"{prompt}"
    )
    return ProviderResponse(provider="dry-run", model=model, text=text)


def run_openai_compatible(prompt: str, system_prompt: str, model: str) -> ProviderResponse:
    base_url = os.environ.get("OPENAI_BASE_URL")
    api_key = os.environ.get("OPENAI_API_KEY")
    if not base_url or not api_key:
        raise ProviderError("OPENAI_BASE_URL and OPENAI_API_KEY are required for openai-compatible mode")
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt},
        ],
    }
    body = json.dumps(payload).encode("utf-8")
    req = request.Request(
        url=base_url.rstrip("/") + "/chat/completions",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    with request.urlopen(req, timeout=60) as response:
        data = json.loads(response.read().decode("utf-8"))
    try:
        text = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as error:
        raise ProviderError(f"unexpected openai-compatible response shape: {error}") from error
    return ProviderResponse(provider="openai-compatible", model=model, text=text)


def run_provider(provider: str, prompt: str, system_prompt: str, model: str) -> ProviderResponse:
    if provider == "dry-run":
        return run_dry(prompt, system_prompt, model)
    if provider == "openai-compatible":
        return run_openai_compatible(prompt, system_prompt, model)
    raise ProviderError(f"unsupported provider: {provider}")
