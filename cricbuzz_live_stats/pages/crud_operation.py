import streamlit as st
import sqlite3
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Cricket Dashboard", layout="wide")

# ---------------- DATABASE ----------------
DB_NAME = "cricket.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_table():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS players (
            player_id INTEGER PRIMARY KEY,
            player_name TEXT,
            matches INTEGER,
            innings INTEGER,
            runs INTEGER,
            average REAL
        )
    """)
    conn.commit()
    conn.close()

def fetch_players():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM players", conn)
    conn.close()
    return df

def add_player(pid, name, matches, innings, runs, avg):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        INSERT OR REPLACE INTO players
        (player_id, player_name, matches, innings, runs, average)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (pid, name, matches, innings, runs, avg))
    conn.commit()
    conn.close()

def update_player(pid, matches, innings, runs, avg):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        UPDATE players
        SET matches=?, innings=?, runs=?, average=?
        WHERE player_id=?
    """, (matches, innings, runs, avg, pid))
    conn.commit()
    conn.close()

def delete_player(pid):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM players WHERE player_id=?", (pid,))
    conn.commit()
    conn.close()

# ---------------- INIT ----------------
create_table()

# ---------------- SIDEBAR ----------------
st.sidebar.title("🏏 Cricket Dashboard")
page = st.sidebar.selectbox("Choose Page", ["CRUD Operations"])

# ---------------- MAIN ----------------
st.title("🛠 Cricket CRUD Operations")

operation = st.selectbox(
    "Choose Operation",
    [
        "Read (View Players)",
        "Create (Add Player)",
        "Update (Edit Player)",
        "Delete (Remove Player)"
    ]
)

st.divider()

# ---------------- READ ----------------
if operation == "Read (View Players)":
    st.subheader("📖 All Players")

    df = fetch_players()   # 🔥 ALWAYS fetch latest data
    if df.empty:
        st.warning("No players found. Please add players.")
    else:
        st.success(f"Total Players: {len(df)}")
        st.dataframe(df, use_container_width=True)

# ---------------- CREATE ----------------
elif operation == "Create (Add Player)":
    st.subheader("➕ Add Player")

    col1, col2 = st.columns(2)

    with col1:
        pid = st.number_input("Player ID", min_value=1, step=1)
        name = st.text_input("Player Name")
        matches = st.number_input("Matches", min_value=0)

    with col2:
        innings = st.number_input("Innings", min_value=0)
        runs = st.number_input("Runs", min_value=0)
        average = st.number_input("Average", format="%.2f")

    if st.button("➕ Add Player"):
        add_player(pid, name, matches, innings, runs, average)
        st.success("✅ Player added successfully")
        st.experimental_rerun()   # 🔥 FORCE REFRESH

# ---------------- UPDATE ----------------
elif operation == "Update (Edit Player)":
    st.subheader("✏️ Update Player")

    df = fetch_players()
    if df.empty:
        st.warning("No players available")
    else:
        pid = st.selectbox("Select Player ID", df["player_id"])

        matches = st.number_input("Matches", min_value=0)
        innings = st.number_input("Innings", min_value=0)
        runs = st.number_input("Runs", min_value=0)
        average = st.number_input("Average", format="%.2f")

        if st.button("✏️ Update Player"):
            update_player(pid, matches, innings, runs, average)
            st.success("✅ Player updated")
            st.experimental_rerun()

# ---------------- DELETE ----------------
elif operation == "Delete (Remove Player)":
    st.subheader("🗑 Delete Player")

    df = fetch_players()
    if df.empty:
        st.warning("No players available")
    else:
        pid = st.selectbox("Select Player ID", df["player_id"])

        if st.button("🗑 Delete Player"):
            delete_player(pid)
            st.success("✅ Player deleted")
            st.experimental_rerun()

# ---------------- FOOTER ----------------
st.markdown("---")
st.info("""
✔ Data added shows immediately in **Read View**  
✔ SQLite + Streamlit CRUD  
✔ No refresh issues  
✔ Interview & project ready  
""")
