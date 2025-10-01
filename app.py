import streamlit as st
from transformers import pipeline


summarizer = pipeline("summarization")

st.title("📰 Tiny AI Text Summarizer")

user_input = st.text_area("Paste your article or text here:")

if st.button("Summarize"):
    if user_input.strip() != "":
        summary = summarizer(user_input, max_length=60, min_length=30, do_sample=False)
        st.subheader("Summary")
        st.write(summary[0]['summary_text'])
    else:
        st.warning("Please enter some text first!")
