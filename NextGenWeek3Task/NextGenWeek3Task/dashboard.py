import streamlit as st
import pandas as pd
import sqlite3

conn = sqlite3.connect("nextgen.db")

applicants = pd.read_sql("SELECT * FROM applicants;", conn)
interns = pd.read_sql("SELECT * FROM interns;", conn)
scores = pd.read_sql("SELECT * FROM hackathon_scores;", conn)

st.title("NextGen Learners Program Dashboard")

domains = ["All"] + sorted(applicants["domain"].unique().tolist())

selected_domain = st.selectbox(
    "Select Domain",
    domains
)

if selected_domain == "All":
    applicants_filtered = applicants
    interns_filtered = interns
    scores_filtered = scores
else:
    applicants_filtered = applicants[
        applicants["domain"] == selected_domain
    ]

    interns_filtered = interns[
        interns["domain"] == selected_domain
    ]

    scores_filtered = scores[
        scores["domain"] == selected_domain
    ]


col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Applicants",
        len(applicants_filtered)
    )

with col2:
    completed = interns_filtered[
        interns_filtered["completion_status"] == "Completed"
    ]

    st.metric(
        "Completed Interns",
        len(completed)
    )


completion = pd.read_sql("""
SELECT
    domain,
    COUNT(*) AS completed
FROM interns
WHERE completion_status='Completed'
GROUP BY domain
""", conn)

if selected_domain != "All":
    completion = completion[
        completion["domain"] == selected_domain
    ]

st.subheader("Completed Interns by Domain")
st.bar_chart(
    completion.set_index("domain")
)


avg_score = pd.read_sql("""
SELECT
domain,
ROUND(AVG(score),2) AS average_score
FROM hackathon_scores
GROUP BY domain
""", conn)

if selected_domain != "All":
    avg_score = avg_score[
        avg_score["domain"] == selected_domain
    ]

st.subheader("Average Hackathon Score")
st.bar_chart(
    avg_score.set_index("domain")
)


top = pd.read_sql("""
SELECT
i.intern_id,
i.domain,
h.score
FROM interns i
JOIN hackathon_scores h
ON i.intern_id=h.intern_id
ORDER BY h.score DESC
LIMIT 10
""", conn)

if selected_domain != "All":
    top = top[
        top["domain"] == selected_domain
    ]

st.subheader("Top 10 Performers")
st.dataframe(top)


conn.close()

