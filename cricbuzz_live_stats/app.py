import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Cricket Dashboard",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🏏 Cricket Dashboard")

page = st.sidebar.selectbox(
    "Choose a page:",
    ["Live Scores", "Player Stats", "Match Analytics"]
)

st.sidebar.checkbox("Show Debug Info")


