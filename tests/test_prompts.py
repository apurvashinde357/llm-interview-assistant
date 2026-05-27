from src.prompts import load


def test_load_generate_questions():
    template = load("generate_questions")
    assert "{jd}" in template
    assert "{n}" in template


def test_load_evaluate_answer():
    template = load("evaluate_answer")
    assert "{question}" in template
    assert "{answer}" in template


def test_format_generate_questions():
    out = load("generate_questions").format(jd="Backend engineer", n=3)
    assert "Backend engineer" in out
    assert "3 interview questions" in out
