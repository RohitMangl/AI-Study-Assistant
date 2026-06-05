import streamlit as st
import pandas as pd
import plotly.express as px
import random

st.set_page_config(
    page_title="Dashboard",
    page_icon="📚",
    layout="wide"
)

# ---------------- HEADER ----------------

st.title("🎓 AI Study Assistant Dashboard")
st.markdown("---")

# ---------------- METRICS ----------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "📖 Study Hours",
        "28",
        "+4"
    )

with col2:
    st.metric(
        "📝 Quizzes Completed",
        "15",
        "+2"
    )

with col3:
    st.metric(
        "🔥 Study Streak",
        "12 Days",
        "+1"
    )

with col4:
    st.metric(
        "🎯 Accuracy",
        "87%",
        "+3%"
    )

st.markdown("---")

# ---------------- CHARTS ----------------

left, right = st.columns(2)

with left:

    st.subheader("📊 Weekly Study Hours")

    study_data = pd.DataFrame({
        "Day": [
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat",
            "Sun"
        ],
        "Hours": [2, 3, 4, 2, 5, 6, 4]
    })

    fig = px.bar(
        study_data,
        x="Day",
        y="Hours",
        title="Hours Studied"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader("📚 Subject Distribution")

    subjects = pd.DataFrame({
        "Subject": [
            "Python",
            "SQL",
            "Power BI",
            "Statistics",
            "ML"
        ],
        "Hours": [12, 8, 6, 5, 4]
    })

    pie = px.pie(
        subjects,
        names="Subject",
        values="Hours"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

# ---------------- PROGRESS ----------------

st.markdown("---")
st.subheader("🎯 Learning Progress")

python_progress = 80
sql_progress = 65
powerbi_progress = 70
ml_progress = 40

st.write("Python")
st.progress(python_progress)

st.write("SQL")
st.progress(sql_progress)

st.write("Power BI")
st.progress(powerbi_progress)

st.write("Machine Learning")
st.progress(ml_progress)

# ---------------- AI RECOMMENDATION ----------------

st.markdown("---")
st.subheader("🤖 AI Study Recommendations")

recommendations = [
    "Complete Python OOP concepts this week.",
    "Practice 20 SQL interview questions.",
    "Build a Power BI dashboard project.",
    "Revise Statistics probability chapter.",
    "Start Machine Learning regression models."
]

st.success(
    random.choice(recommendations)
)

# ---------------- RECENT ACTIVITY ----------------

st.markdown("---")
st.subheader("📜 Recent Activities")

activity = pd.DataFrame({
    "Date":[
        "2026-06-01",
        "2026-06-02",
        "2026-06-03",
        "2026-06-04"
    ],
    "Activity":[
        "Completed Python Quiz",
        "Uploaded Notes PDF",
        "Generated Study Plan",
        "Asked AI 12 Questions"
    ]
})

st.dataframe(
    activity,
    use_container_width=True
)

# ---------------- MOTIVATION ----------------

st.markdown("---")

quotes = [
    "Success is the sum of small efforts repeated daily.",
    "Consistency beats intensity.",
    "Learn something today your future self will thank you for.",
    "Every expert was once a beginner."
]

st.info(
    "💡 " + random.choice(quotes)
)