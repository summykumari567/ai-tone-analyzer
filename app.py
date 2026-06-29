import streamlit as st
from src.generator import analyze_tone

st.set_page_config(page_title="AI Tone Analyzer")

st.title("🎭 AI Tone Analyzer")

text = st.text_area(
    "Enter Text",
    placeholder="Paste your email, message, blog, or any text..."
)

if st.button("Analyze Tone"):

    if text:

        result = analyze_tone(text)

        st.subheader("Tone Analysis")

        st.write(result)

    else:
        st.warning("Please enter some text.")