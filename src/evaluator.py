"""Evaluate a candidate's answer against a rubric."""
import json
from .prompts import load
from .providers import call_claude


def evaluate(question: str, answer: str) -> dict:
    prompt = load("evaluate_answer").format(question=question, answer=answer)
    resp = call_claude(prompt)
    return json.loads(resp.text)
