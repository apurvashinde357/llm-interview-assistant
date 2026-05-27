"""Run the same prompt through Claude and GPT-4o, return both responses."""
from concurrent.futures import ThreadPoolExecutor
from .providers import call_claude, call_openai, LLMResponse


def run_both(prompt: str, max_tokens: int = 1024) -> dict[str, LLMResponse]:
    """Call both providers in parallel."""
    with ThreadPoolExecutor(max_workers=2) as pool:
        fut_claude = pool.submit(call_claude, prompt, max_tokens)
        fut_openai = pool.submit(call_openai, prompt, max_tokens)
        return {"claude": fut_claude.result(), "openai": fut_openai.result()}
