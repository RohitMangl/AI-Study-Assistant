import streamlit as st

from modules.pdf_reader import extract_text

st.title("PDF Reader")

pdf = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if pdf:

    text = extract_text(pdf)

    st.write(text[:5000])