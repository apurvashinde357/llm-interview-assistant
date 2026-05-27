"""Generate interview questions from a job description."""
import argparse
import json
from .prompts import load
from .providers import call_claude


def generate_questions(jd: str, n: int = 5) -> dict:
    prompt = load("generate_questions").format(jd=jd, n=n)
    resp = call_claude(prompt)
    return json.loads(resp.text)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jd", required=True)
    parser.add_argument("--n", type=int, default=5)
    args = parser.parse_args()
    print(json.dumps(generate_questions(args.jd, args.n), indent=2))


if __name__ == "__main__":
    main()
