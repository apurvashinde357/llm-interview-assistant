"""Prompt loader — reads versioned templates from disk."""
from pathlib import Path

PROMPTS_DIR = Path(__file__).parent.parent / "prompts"


def load(name: str, version: str = "v1") -> str:
    path = PROMPTS_DIR / version / f"{name}.txt"
    return path.read_text()
