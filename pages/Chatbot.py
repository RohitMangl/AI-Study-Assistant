import streamlit as st
from modules.chatbot import ask_ai

st.title("AI Study Chatbot")

question = st.text_input(
    "Ask any question"
)

if st.button("Ask"):

    answer = ask_ai(question)

    st.success(answer)