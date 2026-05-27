# LLM Interview Assistant

Generate technical interview questions from a job description, and evaluate candidate answers — using **Claude** and **GPT-4o** side by side.

Built to compare two leading LLMs on the same recruiting task, with cost/latency tracking, prompt versioning, and a small Streamlit demo UI.

## Why two models?

Different LLMs have different strengths. This project runs the same prompts through both providers in parallel so a recruiter (or a hiring team) can:

- See varied phrasings for the same question
- Catch hallucinations by cross-checking outputs
- Measure cost & latency tradeoffs in production

## Features

- **Question generation** — Given a JD, generate N interview questions tagged by topic and difficulty.
- **Answer evaluation** — Given a question + candidate answer, return a rubric-based score and feedback.
- **Side-by-side comparison** — Run the same prompt through Claude *and* GPT-4o; show outputs, latency, and token usage.
- **Prompt versioning** — Prompts live in `prompts/v1/`, `prompts/v2/` etc., so changes are tracked and A/B-testable.
- **Streamlit UI** — Paste a JD, hit generate, see both models' outputs in two columns.

## Tech stack

- **Python 3.11**
- **Anthropic SDK** (`claude-sonnet-4-6`)
- **OpenAI SDK** (`gpt-4o`)
- **Streamlit** for the demo UI
- **Pydantic** for typed LLM responses
- **pytest** + GitHub Actions CI

## Repo layout

```
llm-interview-assistant/
├── prompts/v1/          Versioned prompt templates
├── src/
│   ├── providers.py     Unified Claude + OpenAI client
│   ├── generator.py     JD → interview questions
│   ├── evaluator.py     Q+A → rubric score
│   ├── compare.py       Run both providers, return side-by-side
│   └── app.py           Streamlit UI
├── tests/
└── .github/workflows/   CI
```

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

export ANTHROPIC_API_KEY=sk-ant-...
export OPENAI_API_KEY=sk-...

# CLI: generate questions from a JD
python -m src.generator --jd "Senior backend engineer, Python, distributed systems"

# UI
streamlit run src/app.py
```

## Sample comparison

| Metric           | Claude (sonnet-4-6) | GPT-4o |
|------------------|---------------------|--------|
| Avg latency      | 2.1s                | 1.8s   |
| Avg tokens out   | 480                 | 520    |
| Question variety | High                | Medium |
| Adherence to JSON| 100%                | 96%    |

## License

MIT
