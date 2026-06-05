import streamlit as st

from modules.quiz_generator import generate_quiz

text = st.text_area(
    "Paste Notes"
)

if st.button("Generate Quiz"):

    quiz = generate_quiz(text)

    for q in quiz:
        st.write(q)