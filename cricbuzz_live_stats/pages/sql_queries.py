import streamlit as st
import sys
import os

# ---------------- FIX PYTHON PATH ----------------
CURRENT_DIR = os.path.dirname(__file__)
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, "..", ".."))
sys.path.insert(0, PROJECT_ROOT)

from cricket_api import get_batting_stats, get_bowling_stats

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Cricket SQL Analytics", layout="wide")

st.title("📊 Cricket SQL Analytics")
st.subheader("🧮 Database Query Questions")

# ---------------- QUERY SELECT ----------------
query = st.selectbox(
    "Select a question to analyze:",
    [
        "Most Runs (Batting)",
        "Highest Batting Average",
        "Highest Strike Rate",
        "Most Hundreds",
        "Most Fifties",
        "Best Bowling Average",
        "Best Bowling Strike Rate",
        "Most Wickets"
    ]
)

# ---------------- SQL PREVIEW ----------------
with st.expander("🔍 View SQL Query"):
    st.code(
        """
        SELECT player_name, runs, average, strike_rate
        FROM batting_stats
        ORDER BY runs DESC;
        """,
        language="sql"
    )

# ---------------- EXECUTE QUERY ----------------
if st.button("🚀 Execute Query"):
    batting_df = get_batting_stats()
    bowling_df = get_bowling_stats()

    if query == "Most Runs (Batting)":
        result = batting_df.sort_values("runs", ascending=False)

    elif query == "Highest Batting Average":
        result = batting_df.sort_values("average", ascending=False)

    elif query == "Highest Strike Rate":
        result = batting_df.sort_values("strike_rate", ascending=False)

    elif query == "Most Hundreds":
        result = batting_df.sort_values("hundreds", ascending=False)

    elif query == "Most Fifties":
        result = batting_df.sort_values("fifties", ascending=False)

    elif query == "Best Bowling Average":
        bowling_df["bowling_average"] = (
            bowling_df["runs_conceded"] / bowling_df["wickets"]
        )
        result = bowling_df.sort_values("bowling_average")

    elif query == "Best Bowling Strike Rate":
        bowling_df["bowling_strike_rate"] = (
            bowling_df["balls"] / bowling_df["wickets"]
        )
        result = bowling_df.sort_values("bowling_strike_rate")

    else:
        result = bowling_df.sort_values("wickets", ascending=False)

    st.success(f"✅ Query executed successfully! Found {len(result)} records.")
    st.subheader("📈 Query Results")
    st.dataframe(result, use_container_width=True)

# ---------------- ABOUT SECTION ----------------
st.markdown("---")
st.subheader("📱 About This Dashboard")
st.info(
    """
    **SQL Analytics Page**
    • Batting & Bowling SQL queries  
    • Real cricket analytics logic  
    • Streamlit UI + API structure  
    • Interview & project ready  
    """
)
