"""Streamlit UI: paste a JD, see Claude and GPT-4o side by side."""
import json
import streamlit as st
from .prompts import load
from .compare import run_both

st.set_page_config(page_title="LLM Interview Assistant", layout="wide")
st.title("LLM Interview Assistant")
st.caption("Generate interview questions from a JD — Claude vs GPT-4o, side by side.")

jd = st.text_area("Job description", height=200)
n = st.slider("Number of questions", 3, 10, 5)

if st.button("Generate", disabled=not jd):
    prompt = load("generate_questions").format(jd=jd, n=n)
    with st.spinner("Calling both models in parallel..."):
        results = run_both(prompt, max_tokens=2048)

    col1, col2 = st.columns(2)
    for col, key in [(col1, "claude"), (col2, "openai")]:
        r = results[key]
        with col:
            st.subheader(f"{r.provider} — {r.model}")
            st.metric("Latency", f"{r.latency_s:.2f}s")
            st.metric("Output tokens", r.output_tokens)
            try:
                parsed = json.loads(r.text)
                for i, q in enumerate(parsed.get("questions", []), 1):
                    st.markdown(f"**{i}. [{q.get('topic')}, {q.get('difficulty')}]** {q.get('question')}")
            except json.JSONDecodeError:
                st.warning("Response was not valid JSON")
                st.code(r.text)
