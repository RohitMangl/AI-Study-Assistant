import plotly.express as px

def study_chart(df):

    fig = px.bar(
        df,
        x="Subject",
        y="Hours",
        title="Study Hours"
    )

    return fig