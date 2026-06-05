import streamlit as st

from modules.study_planner import create_plan
from modules.analytics import study_chart

subjects = st.text_input(
    "Subjects separated by commas"
)

if st.button("Create Plan"):

    df = create_plan(
        subjects.split(",")
    )

    st.dataframe(df)

    st.plotly_chart(
        study_chart(df)
    )