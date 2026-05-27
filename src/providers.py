"""Unified interface over Claude and OpenAI with latency + token tracking."""
import os
import time
from dataclasses import dataclass
from anthropic import Anthropic
from openai import OpenAI

CLAUDE_MODEL = "claude-sonnet-4-6"
OPENAI_MODEL = "gpt-4o"


@dataclass
class LLMResponse:
    provider: str
    model: str
    text: str
    latency_s: float
    input_tokens: int
    output_tokens: int


_anthropic = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))
_openai = OpenAI(api_key=os.environ.get("OPENAI_API_KEY", ""))


def call_claude(prompt: str, max_tokens: int = 1024) -> LLMResponse:
    t0 = time.time()
    resp = _anthropic.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
    )
    return LLMResponse(
        provider="anthropic",
        model=CLAUDE_MODEL,
        text=resp.content[0].text,
        latency_s=time.time() - t0,
        input_tokens=resp.usage.input_tokens,
        output_tokens=resp.usage.output_tokens,
    )


def call_openai(prompt: str, max_tokens: int = 1024) -> LLMResponse:
    t0 = time.time()
    resp = _openai.chat.completions.create(
        model=OPENAI_MODEL,
        max_tokens=max_tokens,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
    )
    return LLMResponse(
        provider="openai",
        model=OPENAI_MODEL,
        text=resp.choices[0].message.content or "",
        latency_s=time.time() - t0,
        input_tokens=resp.usage.prompt_tokens,
        output_tokens=resp.usage.completion_tokens,
    )
