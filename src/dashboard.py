"""Dashboard sections shown on the screen."""

import altair as alt
import pandas as pd
import streamlit as st

from src.vectorizer import top_keywords

SCORE = "Match Score (%)"
SKILL_SCORE = "Skill Match (%)"
BLUE, GREY = "#2563EB", "#E5EAF3"

STYLE = """
<style>
h1 {
    background: linear-gradient(90deg, #1E3A8A, #4F8BF9);
    color: white !important;
    padding: 1.2rem 1.5rem !important;
    border-radius: 14px;
}
[data-testid="stMetric"] {
    background: rgba(79, 139, 249, 0.08);
    border-left: 6px solid #4F8BF9;
}
</style>
"""


def donut_chart(value: float) -> alt.LayerChart:
    """Return a ring chart with the percentage written in the middle."""
    data = pd.DataFrame(
        {"Part": ["Score", "Rest"], "Value": [value, 100 - value], "Order": [1, 2]}
    )
    ring = (
        alt.Chart(data)
        .mark_arc(innerRadius=60, outerRadius=85, cornerRadius=4)
        .encode(
            theta=alt.Theta("Value:Q", stack=True),
            order="Order:Q",
            color=alt.Color(
                "Part:N",
                scale=alt.Scale(domain=["Score", "Rest"], range=[BLUE, GREY]),
                legend=None,
            ),
        )
    )
    label = (
        alt.Chart(pd.DataFrame({"Text": [f"{value:.1f}%"]}))
        .mark_text(fontSize=26, fontWeight="bold", color=BLUE)
        .encode(text="Text:N")
    )
    return (ring + label).properties(height=200, background="transparent")


def show_summary(ranking: pd.DataFrame) -> None:
    """Show the main numbers as cards."""
    st.markdown(STYLE, unsafe_allow_html=True)
    best = ranking.iloc[0]
    first, second, third = st.columns(3)
    first.metric("Total Candidates", len(ranking), border=True)
    second.metric("Highest Score", f"{best[SCORE]:.2f}%", border=True)
    third.metric("Average Score", f"{ranking[SCORE].mean():.2f}%", border=True)
    st.success(f":trophy: Top candidate: **{best['Candidate']}**")


def show_score_circles(ranking: pd.DataFrame) -> None:
    """Show one circle chart for every candidate, three in a row."""
    st.subheader("Score Comparison")
    choice = st.radio("Show", [SCORE, SKILL_SCORE], horizontal=True)

    for start in range(0, len(ranking), 3):
        columns = st.columns(3)
        for column, (_, row) in zip(columns, ranking.iloc[start : start + 3].iterrows()):
            with column.container(border=True):
                st.markdown(f"**#{row['Rank']}  {row['Candidate']}**")
                st.altair_chart(donut_chart(row[choice]), key=f"donut_{row['Rank']}")
                st.caption(
                    f"Skills: {row['Skills Matched']} matched | "
                    f"Experience: {row['Experience Check']}"
                )


def show_ranking_tab(ranking: pd.DataFrame) -> None:
    """Show the score circles, ranking table and download button."""
    show_score_circles(ranking)

    st.subheader("Full Ranking")
    st.dataframe(
        ranking,
        hide_index=True,
        column_order=[
            "Rank", "Candidate", SCORE, SKILL_SCORE, "Experience (years)",
            "Experience Check", "Matched Skills", "Missing Skills", "Work History",
        ],
        column_config={
            name: st.column_config.ProgressColumn(
                name, min_value=0, max_value=100, format="%.2f%%"
            )
            for name in (SCORE, SKILL_SCORE)
        },
    )

    st.download_button(
        "Download ranking (CSV)",
        data=ranking.to_csv(index=False).encode("utf-8-sig"),
        file_name="talentlens_ranking.csv",
        mime="text/csv",
        type="primary",
    )


def show_details_tab(ranking: pd.DataFrame) -> None:
    """Show all details of one selected candidate."""
    position = st.selectbox(
        "Select a candidate",
        range(len(ranking)),
        format_func=lambda i: f"Rank {i + 1}: {ranking.iloc[i]['Candidate']}",
    )
    row = ranking.iloc[position]

    for column, name in zip(st.columns(2), (SCORE, SKILL_SCORE)):
        with column.container(border=True):
            st.markdown(f"**{name}**")
            st.altair_chart(donut_chart(row[name]), key=f"detail_{name}")

    left, right = st.columns(2)
    with left:
        st.subheader(":white_check_mark: Matched Skills")
        st.success(row["Matched Skills"])
    with right:
        st.subheader(":x: Missing Skills")
        st.error(row["Missing Skills"])

    st.subheader(":briefcase: Work Experience")
    st.info(f"{row['Experience Check']}\n\n{row['Work History']}")


def show_keywords_tab(table: pd.DataFrame) -> None:
    """Show the top TF-IDF words of every document."""
    for row, name in enumerate(table.index):
        with st.expander(name):
            st.dataframe(top_keywords(table, row), hide_index=True)



