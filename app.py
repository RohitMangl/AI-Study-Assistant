import streamlit as st

def load_css():
    with open("assets/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

from modules.auth import (
    register_user,
    login_user
)

st.set_page_config(
    page_title="AI Study Assistant",
    layout="wide"
)

menu = st.sidebar.selectbox(
    "Menu",
    ["Login","Register"]
)

if menu=="Register":

    st.title("Register")

    user = st.text_input("Username")

    pwd = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Register"):

        register_user(user,pwd)

        st.success(
            "Registration Successful"
        )

if menu=="Login":

    st.title("Login")

    user = st.text_input("Username")

    pwd = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        result = login_user(
            user,
            pwd
        )

        if result:
            st.success(
                "Login Success"
            )

            st.info(
                "Use left sidebar pages"
            )

        else:
            st.error(
                "Invalid Credentials"
            )