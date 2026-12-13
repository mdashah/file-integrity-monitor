import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="FileWatch Dashboard",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 FileWatch Dashboard")

log_file = Path("filewatch.log")

if not log_file.exists():
    st.error("filewatch.log not found")
    st.stop()

with open(log_file, "r") as file:
    logs = file.readlines()

added = 0
modified = 0
deleted = 0

for line in logs:

    if "Added:" in line:
        added += 1

    elif "Modified:" in line:
        modified += 1

    elif "Deleted:" in line:
        deleted += 1

total_alerts = added + modified + deleted

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Alerts",
        total_alerts
    )

with col2:
    st.metric(
        "Added Files",
        added
    )

with col3:
    st.metric(
        "Modified Files",
        modified
    )

with col4:
    st.metric(
        "Deleted Files",
        deleted
    )

st.divider()
st.subheader("Recent Security Events")

events = []

for line in logs:

    if (
        "Added:" in line
        or "Modified:" in line
        or "Deleted:" in line
    ):

        events.append(line.strip())

if events:

    df = pd.DataFrame(
        events,
        columns=["Event"]
    )

    st.dataframe(
        df,
        use_container_width=True
    )

else:

    st.info(
        "No security events found."
    )

st.divider()

st.subheader("Raw Log Records")

st.text_area(
    "Logs",
    "".join(logs),
    height=300
)