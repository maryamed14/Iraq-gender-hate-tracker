from pathlib import Path

import streamlit as st
import plotly.express as px

from iraq_gender_hate_tracker.statistics import (
    load_data,
    get_summary,
    get_daily_trends,
    get_category_distribution,
    get_platform_distribution
)

# Page configuration
st.set_page_config(
    page_title="Iraq Gender Hate Tracker",
    layout="wide"
)

# Load dataset
DATA_PATH = (
    Path(__file__).resolve().parent
    / "data/sample/posts.csv"
)

df = load_data(DATA_PATH)

# Calculate statistics
summary = get_summary(df)
daily = get_daily_trends(df)
categories = get_category_distribution(df)
platforms = get_platform_distribution(df)

# Dashboard header
st.title("Iraq Gender Hate Tracker")

st.caption(
    "Monitoring gender-based online violence "
    "against women in Iraq"
)

st.info(
    "Research prototype — synthetic data only. "
    "These figures do not represent actual findings."
)

# Summary metrics
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Monitored Posts",
        f"{summary['total_posts']:,}"
    )

with col2:
    st.metric(
        "Flagged Hate / Abuse",
        f"{summary['flagged_posts']:,}"
    )

    st.caption(
        f"{summary['flagged_rate']}% "
        "of monitored content"
    )

# Charts
col1, col2 = st.columns(2)

with col1:

    st.subheader("Flagged Content Over Time")

    fig = px.line(
        daily,
        x="date",
        y="flagged_posts",
        markers=True,
        labels={
            "date": "Date",
            "flagged_posts": "Flagged Posts"
        },
        color_discrete_sequence=["#8245BC"]
    )

    fig.update_yaxes(rangemode="tozero")

    st.plotly_chart(fig)

with col2:

    st.subheader("Types of Flagged Content")

    fig = px.pie(
        categories,
        names="category",
        values="count",
        hole=0.6,
        color_discrete_sequence=[
            "#8245BC",
            "#DB78A6",
            "#59A9AE",
            "#F1B34E",
            "#A7A3B8"
        ]
    )

    st.plotly_chart(fig)

# Platform distribution
st.subheader("Monitored Content by Platform")

fig = px.bar(
    platforms,
    x="count",
    y="platform",
    orientation="h",
    text="count",
    labels={
        "count": "Monitored Posts",
        "platform": "Platform"
    },
    color_discrete_sequence=["#8245BC"]
)

fig.update_layout(
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig)

# Footer
st.divider()

st.caption(
    "Iraq Gender Hate Tracker | "
    "Independent Research Project | v0.1"
)
